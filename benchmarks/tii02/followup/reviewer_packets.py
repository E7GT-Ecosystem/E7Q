# SPDX-License-Identifier: Apache-2.0
"""Equal-information reviewer packets; no reviewer execution or result inference."""
import argparse, copy, hashlib, json
from pathlib import Path

def main():
    p=argparse.ArgumentParser();p.add_argument("prior",type=Path);p.add_argument("--output",type=Path,required=True);args=p.parse_args()
    raw=args.prior.read_bytes()
    if hashlib.sha256(raw).hexdigest()!="ed8f0f417ea13d61ccb64e480e869b4e02ed5713b203da0d70223451120ef582": raise RuntimeError("source mismatch")
    report=json.loads(raw)
    packets=[]
    for i,r in enumerate(report["rows"]):
        common={k:copy.deepcopy(r[k]) for k in ("source","emitted","projection","mapping","counts","transpile_options","parameters","shots","seed_simulator","baseline_console","A")}
        common.update(criterion=report["criterion"],direct_config=report["direct_config"],versions=report["versions"],qedc=report["qedc"])
        # Both packets get identical input and the same raw B/C checker observations.
        # Neither is given oracle answers or the experiment's final score-admission outcome.
        common["observations"]={"direct":r["B"]["raw"],"wrapped_backend":r["C"]["raw"]["payload"]["raw_result"]}
        plain=copy.deepcopy(common)
        receipt=r["C"]["raw"]
        plain["wrapped_execution_log"]={"configuration":receipt["payload"]["configuration"],"worker":receipt["payload"]["worker"],"resource_use":receipt["payload"]["resource_use"],"method":receipt["payload"]["method"],"backend":receipt["payload"]["backend"],"outcome":receipt["payload"]["outcome"],"source_refs":receipt["provenance"]["source_refs"]}
        structured=copy.deepcopy(plain);structured["structured_receipt"]=receipt
        for label,content in zip(("X","Y") if i%2==0 else ("Y","X"),(plain,structured)):
            packets.append({"task":f"{i+1:02d}-{label}","content":content})
    args.output.write_text(json.dumps({"scope":"pilot packet generator; masked labels only, obvious format and public prior prevent true blinding","tasks":packets},indent=2)+"\n")
if __name__=="__main__": main()
