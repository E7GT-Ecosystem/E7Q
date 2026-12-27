# SPDX-License-Identifier: Apache-2.0
"""TII-02 phase-1 matched arms; bounded local experiment, not provider execution."""
import argparse, contextlib, hashlib, io, json, os, platform, subprocess, sys, tempfile, time
from pathlib import Path
from importlib.metadata import version

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tii01"))
import run as t
from qedcbench.grovers.qiskit.grovers_kernel import GroversSearch
from qedcbench.amplitude_estimation.qiskit.ae_kernel import AmplitudeEstimation
from qedcbench.quops.quops_benchmark import get_circuits

EXPECTED = ["quops-c1_m1_br-s1","quops-c1_m1_rr-s1","grover-1","ae-0.25"]
def generate(name):
    if name.startswith("quops"):
        cs,info=get_circuits(4,2,max_circuits=2,num_mirrors=2,seed=1)
        key=name.removeprefix("quops-").removesuffix("-s1")
        return cs["4"][key],{"width":4,"depth":2,"max_circuits":2,"num_mirrors":2,"seed":1,"target":info["targets"][key]}
    if name=="grover-1":
        return GroversSearch(2,1,1,False),{"width":2,"marked":1,"iterations":1,"shim":False}
    return AmplitudeEstimation(1,2,0.25).decompose().decompose().decompose(),{"state_qubits":1,"counting_qubits":2,"amplitude":0.25,"decompositions":3}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--qedc-root",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    args=p.parse_args()
    start=time.monotonic()
    head=subprocess.check_output(["git","-C",str(args.qedc_root),"rev-parse","HEAD"],text=True).strip()
    if head!=t.PIN or subprocess.check_output(["git","-C",str(args.qedc_root),"status","--porcelain","--untracked-files=no"],text=True).strip():
        raise RuntimeError("QED-C commit or cleanliness mismatch")
    import qedcbench.quops.quops_benchmark as source
    if not Path(source.__file__).resolve().is_relative_to(args.qedc_root.resolve()):
        raise RuntimeError("QED-C import location mismatch")
    editions={k:version(k) for k in ("qedcbench","qiskit","qiskit-aer","numpy","mqt.qcec","pyzx")}
    if any(editions[k]!=v for k,v in {"qedcbench":"2.0.11","qiskit":"2.5.0","qiskit-aer":"0.18.4","mqt.qcec":"3.9.0","pyzx":"0.10.6"}.items()):
        raise RuntimeError("edition mismatch")
    report={"scope":"internal prospective one-pass matched arm pilot; no independent execution or calibrated timings",
            "qedc":head,"python":sys.version,"platform":platform.platform(),"cpu":platform.machine(),
            "cpu_count":os.cpu_count(),"versions":editions,
            "freeze":subprocess.check_output([sys.executable,"-m","pip","freeze"],text=True).splitlines(),
            "tii01_run_sha256":t.digest(Path(t.__file__).read_bytes()),"runner_sha256":t.digest(Path(__file__).read_bytes()),
            "budget_seconds":240,"criterion":t.qcec.NUMERICAL_GLOBAL_PHASE_CRITERION,"matrix_tolerance":t.TOL,
            "direct_config":{"timeout":5,"outer_seconds":12,"nthreads":1,"parallel":False,"max_sims":16,"seed":0,"memory_bytes":t.BUDGET},
            "rows":[]}
    def save():
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    for index,(name,level) in enumerate((n,l) for n in EXPECTED for l in (1,2)):
        row={"id":f"{name}-L{level}","level":level,"status":"BLOCKED","score_published":None}
        report["rows"].append(row)
        if time.monotonic()-start>210:
            row["reason"]="remaining wall budget too small";save();continue
        output=io.StringIO()
        try:
            with contextlib.redirect_stdout(output),contextlib.redirect_stderr(output):
                c,params=generate(name)
                emitted,counts,opts,elapsed=t.baseline(c,level)
            row.update(parameters=params,shots=256,seed_simulator=17,transpile_options=opts,
                       source=t.capture(c),emitted=t.capture(emitted),counts=counts,baseline_seconds=elapsed)
            score=float(t.metrics.hellinger_fidelity_with_expected(counts,t.ideal_probs(c)))
            row["A"]={"score":score,"would_admit":True,"scope":"ordinary baseline; capture shared by controls"}
            marker=time.monotonic()
            try:
                oracle=t.matrix_check(c,emitted)
            except Exception as e:
                oracle={"status":"NOT_ASSESSED","reason":type(e).__name__+": "+str(e)}
            row["oracle"]=oracle
            row["reference_seconds"]=time.monotonic()-marker
            marker=time.monotonic()
            _,ma=t.prefix(c);_,mb=t.prefix(emitted)
            map_ok=(c.num_qubits==emitted.num_qubits and c.num_clbits==emitted.num_clbits and ma==mb)
            row["mapping"]={"source":ma,"emitted":mb,"match":map_ok}
            with tempfile.TemporaryDirectory() as folder:
                paths=[Path(folder)/"source.qasm",Path(folder)/"emit.qasm"]
                for path,circuit in zip(paths,(c,emitted)):
                    path.write_text(t.projection(circuit)+"\n")
                refs=tuple("sha256:"+t.digest(path.read_bytes()) for path in paths)
                row["projection"]={"source":paths[0].read_text(),"emitted":paths[1].read_text(),"refs":refs}
                row["shared_projection_seconds"]=time.monotonic()-marker
                for arm in (("B","C") if index%2==0 else ("C","B")):
                    tic=time.monotonic()
                    try:
                        if arm=="B":
                            raw=t.direct_bounded("qcec",*paths)
                            verdict=raw["result"].get("equivalence")
                            status=t.qcec.map_verdict(str(verdict),t.qcec.NUMERICAL_GLOBAL_PHASE_CRITERION["id"])[0] if verdict else "BLOCKED"
                        else:
                            raw=t.qcec.evaluate(*paths,criterion=t.qcec.NUMERICAL_GLOBAL_PHASE_CRITERION,
                                           source_refs=refs,created_at=t.STAMP,timeout_seconds=5,memory_limit_bytes=t.BUDGET)
                            status=raw["payload"]["outcome"]["status"]
                        row[arm]={"raw":raw,"status":status,"would_admit":bool(map_ok and status=="PASS")}
                    except Exception as exc:
                        row[arm]={"status":"BLOCKED","reason":type(exc).__name__+": "+str(exc),"would_admit":False}
                    row[arm]["elapsed_seconds"]=time.monotonic()-tic
            row["status"]="ASSESSED"
            # Numeric baseline score retained as observation; actual admission also requires oracle agreement.
            if oracle["status"]=="PASS" and row["C"]["would_admit"]:
                row["score_published"]=score
        except Exception as exc:
            row["reason"]=type(exc).__name__+": "+str(exc)
            for arm in ("B","C"):
                row.setdefault(arm,{"status":"BLOCKED","would_admit":False})
        row["baseline_console"]=output.getvalue()
        save()
        print(row["id"],row.get("oracle",{}).get("status"),[row.get(a,{}).get("status") for a in ("B","C")],row.get("reason",""),flush=True)
    report["elapsed_seconds"]=time.monotonic()-start
    save()
if __name__=="__main__":
    main()
