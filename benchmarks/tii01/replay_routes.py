# SPDX-License-Identifier: Apache-2.0
"""Replay stored commitments and the decisive existing E7Q routes.

PyZX one-sided reduction is not decisive; its variable timeout is not required
to reproduce. Replay does not recompile or rerun noisy baseline execution.
Run only against trusted experiment-produced QPY, not arbitrary supplied QPY.
"""
import argparse
import gzip
import json
from pathlib import Path
import tempfile
from run import restore, matrix_check, native, digest, qcec, STAMP, BUDGET, TOL

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("report",type=Path)
    parser.add_argument("--output",type=Path,required=True)
    args=parser.parse_args()
    raw=gzip.decompress(args.report.read_bytes()) if args.report.suffix==".gz" else args.report.read_bytes()
    report=json.loads(raw)
    checks=[]
    with tempfile.TemporaryDirectory() as tmp:
        for i,row in enumerate(report["cases"]):
            expected=row["assurance"]
            a,b=restore(row["source"]),restore(row["emitted"])
            oracle=matrix_check(a,b)
            native_status=native(a,b)["status"]
            status=None
            if row["kind"]=="upstream-kernel":
                p=expected["projection"]
                paths=[]
                for name,ref in zip(("source","emitted"),p["sha256"]):
                    text=p[name]
                    if "sha256:"+digest(text.encode())!=ref:
                        raise ValueError("projection digest mismatch")
                    path=Path(tmp)/f"{i}-{name}.qasm"
                    path.write_text(text)
                    paths.append(path)
                check=qcec.evaluate(*paths,criterion=qcec.NUMERICAL_GLOBAL_PHASE_CRITERION,
                                    source_refs=tuple(p["sha256"]),created_at=STAMP,
                                    timeout_seconds=5,memory_limit_bytes=BUDGET)
                status=check["payload"]["outcome"]["status"]
                match=status==expected["qcec"]["payload"]["outcome"]["status"]
            else:
                match=native_status==expected["native"]["status"]=="FAIL"
            match=match and oracle["status"]==expected["oracle"]["status"] and abs(
                oracle.get("max_error",0)-expected["oracle"].get("max_error",0))<=TOL
            match=match and oracle.get("source_map")==expected["oracle"].get("source_map") and oracle.get("emitted_map")==expected["oracle"].get("emitted_map")
            if expected["oracle"].get("witness"):
                match=match and oracle["witness"]["output_fidelity"]<1-TOL
            checks.append({"id":row["id"],"oracle":oracle["status"],"native":native_status,
                           "qcec":status,"match":bool(match)})
    args.output.write_text(json.dumps({"report_sha256":digest(raw),"checks":checks,
        "scope":"fresh local venv, stored QPY and decisive route replay; no independent host"},
        indent=2)+"\n")
    if not all(c["match"] for c in checks):
        raise SystemExit(1)

if __name__=="__main__":
    main()
