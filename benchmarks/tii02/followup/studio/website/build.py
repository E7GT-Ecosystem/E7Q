# SPDX-License-Identifier: Apache-2.0
"""Create an isolated, deterministic website overlay; never deploy it."""
import argparse
import hashlib
from pathlib import Path
import shutil
import zipfile

HERE = Path(__file__).resolve().parent
STUDIO = HERE.parent / "index.html"
PIN = "4b210f405daa12c134b3223b9f7b9351260a473225de7a77a300f3a233646959"
FILES = ("index.html", "style.css", "pilot/index.html")
DOCS = ("README.md", "TUNCHUB_HANDOFF.md", "QA_RESULTS.md", "test_overlay.py")
LICENSES = ("LICENSE", "LICENSE-DOCS", "NOTICE")


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def build(out, archive):
    if sha(STUDIO) != PIN:
        raise ValueError("Studio pin mismatch; stop for explicit review")
    if out.exists() or archive.exists():
        raise FileExistsError("Use fresh output directory and ZIP path")
    for f in (*DOCS, *LICENSES):
        if not (HERE / f).is_file():
            raise FileNotFoundError(f)
    out.mkdir(parents=True)
    root = out / "site" / "e7q"
    for f in FILES:
        target = root / f
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(HERE / "e7q" / f, target)
    (root / "studio").mkdir()
    shutil.copyfile(STUDIO, root / "studio" / "index.html")
    for f in (*DOCS, *LICENSES):
        shutil.copyfile(HERE / f, out / f)
    files = sorted(p for p in out.rglob("*") if p.is_file())
    (out / "SHA256SUMS").write_text(
        "".join(f"{sha(p)}  {p.relative_to(out).as_posix()}\n" for p in files),
        encoding="utf-8")
    archive.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(archive, "x", compression=zipfile.ZIP_DEFLATED) as z:
        for f in sorted(p for p in out.rglob("*") if p.is_file()):
            info = zipfile.ZipInfo(f.relative_to(out).as_posix(), (2020, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            z.writestr(info, f.read_bytes())
    print(f"Built {archive}; SHA-256 {sha(archive)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--zip", type=Path, required=True)
    opts = parser.parse_args()
    build(opts.output, opts.zip)
