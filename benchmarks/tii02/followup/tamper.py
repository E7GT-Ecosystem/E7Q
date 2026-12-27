# SPDX-License-Identifier: Apache-2.0
"""Benchmark-only adversarial validation; no production admission changes."""
import copy, hashlib, json, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"tii01"))
import run as t
from e7q.ir.canonical import identified_digest

PIN="ed8f0f417ea13d61ccb64e480e869b4e02ed5713b203da0d70223451120ef582"

def validate(row, template):
    """Check all declared bindings for this bounded stored-evidence format."""
    checks={}
    try:
        a,b=t.restore(row["source"]),t.restore(row["emitted"])
        actual=t.matrix_check(a,b)
        stored=row["oracle"]
        checks["oracle"]=actual["status"]==stored["status"] and abs(actual.get("max_error",0)-stored.get("max_error",0))<=t.TOL and actual.get("source_map")==stored.get("source_map") and actual.get("emitted_map")==stored.get("emitted_map")
        checks["map"]=row["mapping"]=={"source":actual["source_map"],"emitted":actual["emitted_map"],"match":a.num_qubits==b.num_qubits and a.num_clbits==b.num_clbits and actual["source_map"]==actual["emitted_map"]}
        checks["witness"]=actual.get("witness")==stored.get("witness")
        # Exact deterministic replay in this pinned same-host fixture only.
        proj=row["projection"]; texts=[proj["source"],proj["emitted"]]
        checks["projection_hashes"]=list(proj["refs"])==["sha256:"+t.digest(x.encode()) for x in texts]
        checks["projection_correspondence"]=all(t.Operator(t.prefix(c)[0]).equiv(t.Operator(t.qasm2.loads(text)),atol=t.TOL,rtol=0) for c,text in zip((a,b),texts))
        receipt=row["C"]["raw"]; payload=receipt["payload"]
        checks["receipt_id"]=receipt["artifact_id"]==identified_digest(receipt,"artifact_id")
        checks["assessment_id"]=payload["assessment_id"]==identified_digest(payload,"assessment_id")
        checks["refs"]=receipt["provenance"]["source_refs"]==proj["refs"]
        checks["config"]=payload["criterion"]==template["criterion"] and payload["configuration"]==template["configuration"] and payload["backend"]==template["backend"]
        outcome=payload["outcome"]
        status=row["C"]["status"]
        verdict=payload["raw_result"].get("equivalence")
        checks["verdict"]=status==outcome["status"] and verdict is not None and t.qcec.map_verdict(str(verdict),payload["criterion"]["id"])[0]==status and status==actual["status"]
        checks["resources"]=payload["resource_use"]["memory_limit_enforced"] and payload["resource_use"]["memory_limit_effective_bytes"]==t.BUDGET and payload["resource_use"]["wall_clock_limit_enforced"] and payload["worker"]["reaped"]
        checks["score"]=row["score_published"]==(row["A"]["score"] if actual["status"]=="PASS" and status=="PASS" and checks["map"] and row["mapping"]["match"] else None)
        checks["counts_score"]=abs(row["A"]["score"]-float(t.metrics.hellinger_fidelity_with_expected(row["counts"],t.ideal_probs(a))))<=t.TOL
        checks["admission"]=row["C"]["would_admit"]==bool(row["mapping"]["match"] and status=="PASS")
    except Exception as exc:
        checks["exception"]=False
        return {"pass":False,"checks":checks,"error":type(exc).__name__+": "+str(exc)}
    return {"pass":all(checks.values()),"checks":checks}

def resign(row):
    r=row["C"]["raw"]; r["payload"]["assessment_id"]=identified_digest(r["payload"],"assessment_id")
    r["artifact_id"]=identified_digest(r,"artifact_id")

def main():
    import argparse
    p=argparse.ArgumentParser(); p.add_argument("prior",type=Path); p.add_argument("--output",type=Path,required=True)
    args=p.parse_args(); raw=args.prior.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=PIN: raise RuntimeError("pinned report mismatch")
    report=json.loads(raw); rows=report["rows"]; good=rows[0]; bad=rows[-1]; template=good["C"]["raw"]["payload"]
    cases=[]
    def case(name,original,edit,rehash=False,expected=False):
        x=copy.deepcopy(original);edit(x)
        if rehash: resign(x)
        result=validate(x,template)
        # Compare with trusted external exact-byte report: regenerated self-digests do not authenticate.
        cases.append({"id":name,"rehash_receipt":rehash,"expected_semantic_pass":expected,"changed_row":x!=original,**result})
    for row in rows: case("control-"+row["id"],row,lambda x:None,expected=True)
    case("source-corrupt",good,lambda x:x["source"].update(sha256="0"*64))
    case("emission-substitution",good,lambda x:x.update(emitted=bad["emitted"]))
    case("projection-digest",good,lambda x:x["projection"]["refs"].__setitem__(0,"sha256:"+"0"*64))
    case("measurement-map",good,lambda x:x["mapping"].update(match=False))
    case("altered-receipt",good,lambda x:x["C"]["raw"]["payload"]["configuration"].update(seed=999))
    case("rehashed-config",good,lambda x:x["C"]["raw"]["payload"]["configuration"].update(seed=999),True)
    case("rehashed-stale-source-ref",good,lambda x:x["C"]["raw"]["provenance"]["source_refs"].__setitem__(0,"sha256:"+"0"*64),True)
    case("missing-verdict",good,lambda x:x["C"]["raw"]["payload"]["raw_result"].pop("equivalence"),True)
    case("missing-witness",bad,lambda x:x["oracle"].update(witness=None))
    case("altered-witness",bad,lambda x:x["oracle"]["witness"].update(output_fidelity=.9))
    case("unauthorised-score",bad,lambda x:x.update(score_published=x["A"]["score"]))
    case("rehashed-resource",good,lambda x:x["C"]["raw"]["payload"]["resource_use"].update(memory_limit_enforced=False),True)
    case("rehashed-verdict",bad,lambda x:(x["C"].update(status="PASS",would_admit=True),x["C"]["raw"]["payload"]["outcome"].update(status="PASS"),x["C"]["raw"]["payload"]["raw_result"].update(equivalence="equivalent"),x.update(score_published=x["A"]["score"])),True)
    # A semantically irrelevant metadata edit can evade semantic validation; pin detects byte substitution.
    case("metadata-rewrite",good,lambda x:x.update(baseline_console="fabricated"),expected=True)
    args.output.write_text(json.dumps({"scope":"benchmark-only checks; neither authentication nor production gate","source_report_sha256":PIN,"cases":cases},indent=2)+"\n")
    print(sum(x["pass"]==x["expected_semantic_pass"] for x in cases),"/",len(cases),"expected controls")
    if not all(x["pass"]==x["expected_semantic_pass"] for x in cases): raise SystemExit(1)
if __name__=="__main__": main()
