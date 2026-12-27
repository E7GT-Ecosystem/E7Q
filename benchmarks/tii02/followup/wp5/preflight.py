# SPDX-License-Identifier: Apache-2.0
"""WP5 operator preparation only. Never executes quantum experiments or installs packages."""
import argparse
import gzip
import hashlib
import importlib.metadata as md
import importlib.util
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys
from datetime import datetime, timezone

PIN = Path(__file__).with_name("PINS.json")
THREADS = {"OPENBLAS_NUM_THREADS": "1", "OMP_NUM_THREADS": "1",
           "PYTHONDONTWRITEBYTECODE": "1"}
MAX_PRIOR = 16 * 1024 * 1024  # preparation cap, not a checker resource budget


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def command(argv, cwd=None):
    try:
        r = subprocess.run(argv, cwd=cwd, capture_output=True, text=True, timeout=30)
        return {"argv": [str(x) for x in argv], "exit": r.returncode,
                "stdout": r.stdout, "stderr": r.stderr}
    except (OSError, subprocess.TimeoutExpired) as exc:
        return {"argv": [str(x) for x in argv], "exit": None, "error": str(exc)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=["historical", "corrected"], required=True)
    parser.add_argument("--e7q", type=Path, required=True)
    parser.add_argument("--qedc", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True,
                        help="new directory outside both checkouts")
    a = parser.parse_args()
    roots = {"e7q": a.e7q.resolve(), "qedc": a.qedc.resolve()}
    out = a.output.resolve()
    if any(out == r or out.is_relative_to(r) for r in roots.values()):
        parser.error("output must be outside both checkouts")
    if any(PIN.resolve().is_relative_to(r) for r in roots.values()):
        parser.error("operator kit must be outside the selected source checkouts")
    try:
        out.mkdir(parents=True, exist_ok=False)
    except OSError as exc:
        parser.error(f"must use a fresh output directory: {exc}")
    pins = json.loads(PIN.read_text())
    mode = pins[a.mode]
    checks = []
    def check(name, ok, actual=None, expected=None):
        checks.append({"name": name, "pass": bool(ok), "actual": actual, "expected": expected})
    def git(root, *args):
        return command(["git", "-C", str(root), *args])
    receipt = {"schema": "e7q-tii02-wp5-preflight-receipt/1",
               "created_utc": datetime.now(timezone.utc).isoformat(),
               "mode": a.mode, "pin_manifest_sha256": sha(PIN.read_bytes()),
               "checks": checks, "operator_independence": "UNATTESTED",
               "host_independence": "UNATTESTED",
               "quantum_execution": "NOT_RUN",
               "public_result_authorized": False,
               "environment": {"python": sys.version, "executable": sys.executable,
                               "platform": platform.platform(), "architecture": platform.machine(),
                               "cpu_count": os.cpu_count(),
                               "thread_env": {k: os.environ.get(k) for k in THREADS}}}
    # Check exact roots, source head and cleanliness, including untracked files.
    for name, root in roots.items():
        expected = mode["head"] if name == "e7q" else pins["qedc_head"]
        top = git(root, "rev-parse", "--show-toplevel")
        head = git(root, "rev-parse", "HEAD")
        dirty = git(root, "status", "--porcelain=v1", "--untracked-files=normal")
        receipt[name] = {"root": str(root), "top": top, "head": head, "status": dirty}
        check(name + "_root", top["exit"] == 0 and Path(top["stdout"].strip()).resolve() == root,
              top.get("stdout", "").strip(), str(root))
        check(name + "_head", head["exit"] == 0 and head.get("stdout", "").strip() == expected,
              head.get("stdout", "").strip(), expected)
        check(name + "_clean", dirty["exit"] == 0 and not dirty.get("stdout", "").strip(),
              dirty.get("stdout", "").strip(), "")
    eq = roots["e7q"]
    for rel, expected in mode["blobs"].items():
        file = eq / rel
        result = git(eq, "hash-object", "--no-filters", str(file))
        actual = result.get("stdout", "").strip()
        check("blob:" + rel, result["exit"] == 0 and actual == expected, actual, expected)
    def read(rel):
        try:
            return (eq / rel).read_bytes()
        except OSError:
            return None
    lock = read(pins["lock_path"])
    check("lock_sha256", lock is not None and sha(lock) == pins["lock_sha256"],
          None if lock is None else sha(lock), pins["lock_sha256"])
    gz = read(pins["prior_path"])
    check("prior_gzip_sha256", gz is not None and sha(gz) == pins["prior_gzip_sha256"],
          None if gz is None else sha(gz), pins["prior_gzip_sha256"])
    prior = None
    if gz is not None and sha(gz) == pins["prior_gzip_sha256"]:
        try:
            import io
            with gzip.GzipFile(fileobj=io.BytesIO(gz)) as fp:
                raw = fp.read(MAX_PRIOR + 1)
            if len(raw) <= MAX_PRIOR:
                prior = raw
        except (OSError, EOFError):
            pass
    check("prior_raw_sha256", prior is not None and sha(prior) == pins["prior_raw_sha256"],
          None if prior is None else sha(prior), pins["prior_raw_sha256"])
    check("python_exact", platform.python_version() == pins["python"], platform.python_version(), pins["python"])
    check("venv", sys.prefix != sys.base_prefix, sys.prefix != sys.base_prefix, True)
    check("linux", sys.platform.startswith("linux"), sys.platform, "linux")
    try:
        import resource
        rlimit = resource.getrlimit(resource.RLIMIT_AS)
    except (ImportError, OSError, ValueError, AttributeError):
        rlimit = None
    check("rlimit_as_available", rlimit is not None, rlimit, "available (not enforcement proof)")
    check("timeout_available", shutil.which("timeout") is not None, shutil.which("timeout"), "GNU timeout")
    # Verify a GNU timeout implementation that supports the preregistered kill grace.
    timeout_v = command(["timeout", "--version"])
    check("gnu_timeout", timeout_v["exit"] == 0 and "GNU coreutils" in timeout_v.get("stdout", ""),
          timeout_v.get("stdout", "").splitlines()[:1], "GNU coreutils")
    for k, expected in THREADS.items():
        check("env:" + k, os.environ.get(k) == expected, os.environ.get(k), expected)
    pp = os.environ.get("PYTHONPATH")
    check("env:PYTHONPATH", pp == str(eq / "src"), pp, str(eq / "src"))
    if lock is not None and sha(lock) == pins["lock_sha256"]:
        try:
            for line in lock.decode("utf-8").splitlines():
                if not line or line.startswith("#"):
                    continue
                pkg, expected = line.split("==", 1)
                try:
                    actual = md.version(pkg)
                except md.PackageNotFoundError:
                    actual = None
                check("version:" + pkg, actual == expected, actual, expected)
        except (ValueError, UnicodeError) as exc:
            check("lock_parse", False, str(exc), "exact version lines")
    try:
        actual = md.version("qedcbench")
    except md.PackageNotFoundError:
        actual = None
    check("qedc_version", actual == pins["qedc_version"], actual, pins["qedc_version"])
    for pkg, root in (("e7q", eq / "src"), ("qedcbench", roots["qedc"]), ("qedclib", roots["qedc"])):
        try:
            spec = importlib.util.find_spec(pkg)
            origin = spec.origin if spec is not None else None
            places = list(spec.submodule_search_locations or []) if spec is not None else []
            paths = [origin] if origin else places
            ok = bool(paths) and all(Path(x).resolve().is_relative_to(root) for x in paths)
        except (ImportError, ValueError, OSError) as exc:
            paths, ok = [str(exc)], False
        check("module_origin:" + pkg, ok, paths, str(root))
    for label, args in (("pip-freeze", ["freeze"]), ("pip-check", ["check"])):
        r = command([sys.executable, "-m", "pip", *args])
        (out / (label + ".json")).write_text(json.dumps(r, indent=2) + "\n")
        check(label, r["exit"] == 0, r["exit"], 0)
    # No quantum command is invoked by this script.
    ready = all(c["pass"] for c in checks)
    receipt["status"] = "PREPARATION_READY" if ready else "BLOCKED_PREFLIGHT"
    receipt["limitations"] = ["Not an independent attestation, no benchmark executed.",
                              "Exact version lock only; wheel digests and fresh installation custody are not verified.",
                              "RLIMIT_AS availability is not actual worker enforcement.",
                              "Module origin is a pre-import inspection, not proof of actual runtime imports."]
    if ready:
        (out / "prior.json").write_bytes(prior)
        py = sys.executable
        def step(id, seconds, script, *args):
            return {"id": id, "cwd": str(eq), "argv": ["timeout", "--kill-after=5s", f"{seconds}s", py, "-B", script, *args],
                    "stdout": str(out / (id + ".stdout.log")), "stderr": str(out / (id + ".stderr.log")),
                    "receipt": str(out / (id + ".receipt.json"))}
        if a.mode == "historical":
            steps = [
                step("replay", 90, "benchmarks/tii02/replay_phase1.py", str(out / "prior.json"), "--output", str(out / "replay.json")),
                step("tii01", 240, "benchmarks/tii01/run.py", "--qedc-root", str(roots["qedc"]), "--output", str(out / "tii01.json")),
                step("phase1", 240, "benchmarks/tii02/run_overhead.py", "--qedc-root", str(roots["qedc"]), "--output", str(out / "phase1.json")),
                step("followup", 240, "benchmarks/tii02/followup/experiment.py", "--prior", str(out / "prior.json"), "--qedc-root", str(roots["qedc"]), "--output", str(out / "followup.json")),
                step("tamper", 90, "benchmarks/tii02/followup/tamper.py", str(out / "prior.json"), "--output", str(out / "tamper.json"))]
        else:
            steps = [
                step("capture-regression", 90, "benchmarks/tii02/followup/test_capture_order.py"),
                step("corrected-followup", 240, "benchmarks/tii02/followup/experiment.py", "--prior", str(out / "prior.json"), "--qedc-root", str(roots["qedc"]), "--output", str(out / "corrected-followup.json"))]
        (out / "command-plan.json").write_text(json.dumps({"mode": a.mode, "steps": steps,
               "execute_once_only": True, "corrected_followup_requires_separate_operator_authorization": a.mode == "corrected",
               "environment_must_be_retained": {**THREADS, "PYTHONPATH": str(eq / "src")}}, indent=2) + "\n")
    (out / "preflight.json").write_text(json.dumps(receipt, indent=2) + "\n")
    print(receipt["status"], f"{sum(c['pass'] for c in checks)}/{len(checks)} preparation checks",
          "— no quantum execution or independence inferred")
    return 0 if ready else 2


if __name__ == "__main__":
    raise SystemExit(main())
