# SPDX-License-Identifier: Apache-2.0
"""Replay stored TII-02 reference decisions and evidence, no checker re-execution."""
import argparse, gzip, hashlib, json, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tii01"))
import run as t
from e7q.ir.canonical import identified_digest

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("reports",type=Path,nargs="+")
    parser.add_argument("--output",type=Path,required=True)
    args=parser.parse_args()
    checks=[]
    for path in args.reports:
        raw=gzip.decompress(path.read_bytes()) if path.suffix==".gz" else path.read_bytes()
        report=json.loads(raw)
        for row in report["rows"]:
            check={"report":path.name,"report_sha256":hashlib.sha256(raw).hexdigest(),"id":row["id"]}
            a,b=t.restore(row["source"]),t.restore(row["emitted"])
            oracle=t.matrix_check(a,b)
            stored=row["oracle"]
            check["reference_match"]=bool(oracle["status"]==stored["status"] and
                abs(oracle.get("max_error",0)-stored.get("max_error",0))<=t.TOL and
                oracle.get("source_map")==stored.get("source_map") and oracle.get("emitted_map")==stored.get("emitted_map"))
            check["witness_match"]=bool(not stored.get("witness") or
                oracle["witness"]["output_fidelity"]<1-t.TOL)
            proj=row["projection"]
            texts=[proj["source"],proj["emitted"]]
            check["projection_commitments"]=list(proj["refs"])==["sha256:"+t.digest(x.encode()) for x in texts]
            check["projection_correspondence"]=all(t.Operator(t.prefix(c)[0]).equiv(t.Operator(t.qasm2.loads(text)),atol=t.TOL,rtol=0) for c,text in zip((a,b),texts))
            receipt=row["C"]["raw"]
            check["receipt_identity"]=receipt["artifact_id"]==identified_digest(receipt,"artifact_id")
            check["receipt_refs"]=receipt["provenance"]["source_refs"]==proj["refs"]
            check["receipt_verdict"]=receipt["payload"]["outcome"]["status"]==row["C"]["status"]
            check["admission"]=bool(all(row[x]["would_admit"]==bool(row["mapping"]["match"] and row[x]["status"]=="PASS") for x in ("B","C"))
                and (row["score_published"] is None if oracle["status"]!="PASS" or not row["C"]["would_admit"] else row["score_published"]==row["A"]["score"]))
            check["pass"]=all(v for k,v in check.items() if k not in ("report","report_sha256","id"))
            checks.append(check)
    args.output.write_text(json.dumps({"scope":"same-host stored reference and receipt replay; no checker execution, authentication or external reproduction","checks":checks},indent=2)+"\n")
    print(f"{sum(x['pass'] for x in checks)}/{len(checks)} rows passed")
    if not all(x["pass"] for x in checks):
        raise SystemExit(1)
if __name__=="__main__":
    main()
