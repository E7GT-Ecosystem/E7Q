# SPDX-License-Identifier: Apache-2.0
"""Bounded matched parent-deadline pilot, fresh workers for both arms."""
import multiprocessing as mp
import resource
import time

BUDGET = 2 * 1024**3
DEADLINE = 5

def direct_worker(pipe, left, right, tolerance, fidelity):
    try:
        resource.setrlimit(resource.RLIMIT_AS, (BUDGET, BUDGET))
        soft, hard = resource.getrlimit(resource.RLIMIT_AS)
        pipe.send({"limits": [soft, hard]})
        from mqt.qcec import verify
        result = verify(left, right, timeout=DEADLINE, nthreads=1, parallel=False,
                        max_sims=16, seed=0, numerical_tolerance=tolerance,
                        fidelity_threshold=fidelity).json()
        pipe.send({"result": result})
    except Exception as exc:
        pipe.send({"error": type(exc).__name__ + ": " + str(exc)})
    finally:
        pipe.close()

def direct(left, right, t):
    ctx = mp.get_context("spawn")
    recv, send = ctx.Pipe(False)
    proc = ctx.Process(target=direct_worker, args=(send, left, right,
        t.qcec.NUMERICAL_TOLERANCE, t.qcec.FIDELITY_THRESHOLD))
    start = time.monotonic()
    proc.start()
    send.close()
    end = start + DEADLINE
    result = {}
    try:
        while time.monotonic() < end:
            if recv.poll(min(.02, max(0, end-time.monotonic()))):
                try:
                    result.update(recv.recv())
                except EOFError:
                    break
            if not proc.is_alive() and not recv.poll():
                break
        proc.join(max(0, end-time.monotonic()))
        late = proc.is_alive() or time.monotonic() > end
        if proc.is_alive():
            proc.terminate()
            proc.join(.1)
        if proc.is_alive():
            proc.kill()
            proc.join(.1)
        result["reaped"] = not proc.is_alive()
        result["exit_code"] = proc.exitcode
        result["deadline_exceeded"] = late
        verdict = result.get("result", {}).get("equivalence")
        result["status"] = t.qcec.map_verdict(str(verdict), t.qcec.NUMERICAL_GLOBAL_PHASE_CRITERION["id"])[0] if verdict and not late and result["reaped"] and proc.exitcode == 0 and result.get("limits")==[BUDGET,BUDGET] else "BLOCKED"
    finally:
        recv.close()
        if not proc.is_alive():
            proc.close()
    result["seconds"] = time.monotonic()-start
    return result

def capture_fresh_baseline(row, source, t, level, log, checkpoint):
    """Preserve acquired evidence before the bounded ideal-score calculation."""
    row["source"] = t.capture(source)
    row["capture_stage"] = "source_captured"
    row["baseline_console"] = log.getvalue()
    checkpoint()
    emitted, counts, opts, elapsed = t.baseline(source, level)
    # Commit acquired baseline metadata even if emitted serialization fails.
    row.update(counts=counts, transpile_options=opts, baseline_seconds=elapsed,
               baseline_console=log.getvalue())
    row["capture_stage"] = "baseline_returned"
    row["emitted"] = t.capture(emitted)
    row["capture_stage"] = "pair_captured"
    checkpoint()
    # Do not evaluate the oracle-domain-dependent score in row.update().
    row["score"] = float(t.metrics.hellinger_fidelity_with_expected(counts, t.ideal_probs(source)))
    return emitted

def mark_blocked(row, exc):
    row["status"] = "BLOCKED"
    row["reason"] = type(exc).__name__ + ": " + str(exc)
    row["score_published"] = None
    for arm in ("B", "C"):
        row.setdefault(arm, {"status": "BLOCKED"})
        row[arm]["admit"] = False

def main():
    import argparse, contextlib, io, json, os, platform, subprocess, sys, tempfile
    from pathlib import Path
    from importlib.metadata import version
    sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"tii01"))
    import run as t
    from qedcbench.grovers.qiskit.grovers_kernel import GroversSearch
    from qedcbench.amplitude_estimation.qiskit.ae_kernel import AmplitudeEstimation
    from qedcbench.quops.quops_benchmark import get_circuits
    import qedcbench.quops.quops_benchmark as source
    p=argparse.ArgumentParser()
    p.add_argument("--prior",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    p.add_argument("--qedc-root",type=Path,required=True)
    args=p.parse_args()
    prior=json.loads(args.prior.read_bytes())
    if t.digest(args.prior.read_bytes())!="ed8f0f417ea13d61ccb64e480e869b4e02ed5713b203da0d70223451120ef582":
        raise RuntimeError("prior digest mismatch")
    head=subprocess.check_output(["git","-C",str(args.qedc_root),"rev-parse","HEAD"],text=True).strip()
    if head!=t.PIN or subprocess.check_output(["git","-C",str(args.qedc_root),"status","--porcelain","--untracked-files=no"],text=True).strip() or not Path(source.__file__).resolve().is_relative_to(args.qedc_root.resolve()):
        raise RuntimeError("QED-C source mismatch")
    versions={k:version(k) for k in ("qedcbench","qiskit","qiskit-aer","mqt.qcec","pyzx","numpy")}
    if any(versions[k]!=v for k,v in {"qedcbench":"2.0.11","qiskit":"2.5.0","qiskit-aer":"0.18.4","mqt.qcec":"3.9.0","pyzx":"0.10.6"}.items()):
        raise RuntimeError("edition mismatch")
    start=time.monotonic()
    report={"scope":"internal matched fresh-worker pilot; not independent or production performance","qedc":head,"versions":versions,"python":sys.version,"platform":platform.platform(),"cpu_count":os.cpu_count(),"thread_environment":{k:os.getenv(k) for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS")},"freeze":subprocess.check_output([sys.executable,"-m","pip","freeze"],text=True).splitlines(),"runner_sha256":t.digest(Path(__file__).read_bytes()),"criterion":t.qcec.NUMERICAL_GLOBAL_PHASE_CRITERION,"matrix_tolerance":t.TOL,"limits":{"parent_seconds":5,"backend_seconds":5,"memory_bytes":BUDGET,"nthreads":1,"parallel":False,"max_sims":16,"seed":0},"rows":[]}
    def save():
        args.output.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    def pair(row,a,b,index):
        marker=time.monotonic()
        row["oracle"]=t.matrix_check(a,b)
        row["reference_seconds"]=time.monotonic()-marker
        marker=time.monotonic()
        with tempfile.TemporaryDirectory() as folder:
            paths=[Path(folder)/"s.qasm",Path(folder)/"e.qasm"]
            for path,c in zip(paths,(a,b)):
                path.write_text(t.projection(c)+"\n")
            texts=[x.read_text() for x in paths]
            refs=tuple("sha256:"+t.digest(x.encode()) for x in texts)
            row["projection"]={"source":texts[0],"emitted":texts[1],"refs":refs}
            row["projection_seconds"]=time.monotonic()-marker
            maps=[t.prefix(c)[1] for c in (a,b)]
            ok=a.num_qubits==b.num_qubits and a.num_clbits==b.num_clbits and maps[0]==maps[1]
            row["mapping"]={"source":maps[0],"emitted":maps[1],"match":ok}
            for arm in (("B","C") if index%2==0 else ("C","B")):
                tick=time.monotonic()
                try:
                    if arm=="B":
                        raw=direct(*texts,t)
                        status=raw["status"]
                    else:
                        raw=t.qcec.evaluate(*paths,criterion=t.qcec.NUMERICAL_GLOBAL_PHASE_CRITERION,source_refs=refs,created_at=t.STAMP,timeout_seconds=DEADLINE,memory_limit_bytes=BUDGET)
                        status=raw["payload"]["outcome"]["status"]
                    row[arm]={"raw":raw,"status":status,"admit":bool(ok and status=="PASS")}
                except Exception as exc:
                    row[arm]={"status":"BLOCKED","admit":False,"error":str(exc)}
                row[arm]["elapsed_seconds"]=time.monotonic()-tick
        row["score_published"]=row.get("score") if row["oracle"]["status"]=="PASS" and row["C"]["admit"] else None
    tasks=[]
    for rep in range(2):
        for r in prior["rows"]:
            tasks.append(("repeat",f'{r["id"]}-r{rep+1}',r,None))
    for seed,depth in [(2,2),(3,3)]:
        for kind in ("br","rr"):
            tasks.extend(("fresh",f"quops-{kind}-s{seed}-d{depth}-L{l}",(seed,depth,kind),l) for l in (1,2))
    for width,marked in [(3,2),(3,5)]:
        tasks.extend(("fresh",f"grover-w{width}-m{marked}-L{l}",(width,marked),l) for l in (1,2))
    for count,amplitude in [(2,.125),(3,.75)]:
        tasks.extend(("fresh",f"ae-c{count}-a{amplitude}-L{l}",(count,amplitude),l) for l in (1,2))
    for i,(cohort,ident,params,level) in enumerate(tasks):
        row={"id":ident,"cohort":cohort,"status":"BLOCKED","score_published":None}
        report["rows"].append(row)
        if time.monotonic()-start>210:
            row["reason"]="remaining wall budget"; save(); continue
        try:
            if cohort=="repeat":
                a,b=t.restore(params["source"]),t.restore(params["emitted"])
                row.update(source=params["source"],emitted=params["emitted"],score=params["A"]["score"],transpile_options=params["transpile_options"])
            else:
                log=io.StringIO()
                row.update(parameters=params, level=level, shots=256, seed_simulator=17,
                           capture_stage="generation_started")
                try:
                    with contextlib.redirect_stdout(log),contextlib.redirect_stderr(log):
                        if ident.startswith("quops"):
                            seed,depth,kind=params
                            circuits,info=get_circuits(4,depth,max_circuits=2,num_mirrors=2,seed=seed)
                            a=circuits["4"]["c1_m1_"+kind]
                        elif ident.startswith("grover"):
                            a=GroversSearch(params[0],params[1],1,False)
                        else:
                            a=AmplitudeEstimation(1,params[0],params[1]).decompose().decompose().decompose()
                        b=capture_fresh_baseline(row,a,t,level,log,save)
                finally:
                    row["baseline_console"]=log.getvalue()
            pair(row,a,b,i)
            row["status"]="ASSESSED"
        except Exception as exc:
            mark_blocked(row,exc)
        save()
        print(ident,row.get("oracle",{}).get("status"),[row.get(k,{}).get("status") for k in ("B","C")],row.get("reason",""),flush=True)
    report["elapsed_seconds"]=time.monotonic()-start
    save()

if __name__=="__main__":
    main()
