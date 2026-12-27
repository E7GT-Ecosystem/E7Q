# SPDX-License-Identifier: Apache-2.0
"""Bounded local QED-C execution and pre-score assurance; never submits hardware."""
import argparse
import base64
import hashlib
import io
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import time
from importlib.metadata import version
from datetime import datetime, timezone
from unittest.mock import patch

import numpy as np
from qiskit import QuantumCircuit, qpy, qasm2, transpile
from qiskit.quantum_info import Operator
from e7q.ir import qcec, pyzx
from e7q.language import Program, Operation, compare, comparison_result
from qedclib.qiskit import execute
from qedclib import metrics

PIN = "8e010fecf3e03ca8056c554a5a38ca7a49d0e7b3"
FIX = "186324434c2745422af683636cbb64af283bac0f"
TOL = 1e-8
STAMP = datetime.now(timezone.utc).isoformat()
CAP = 4
BUDGET = 2 * 1024**3

def digest(raw):
    return hashlib.sha256(raw).hexdigest()

def capture(c):
    stream = io.BytesIO()
    qpy.dump(c, stream)
    raw = stream.getvalue()
    return {"qpy_base64": base64.b64encode(raw).decode(), "sha256": digest(raw),
            "circuit": str(c), "width": c.num_qubits, "bits": c.num_clbits,
            "layout": None if c.layout is None else str(c.layout),
            "global_phase": float(c.global_phase)}

def restore(record):
    raw = base64.b64decode(record["qpy_base64"], validate=True)
    if digest(raw) != record["sha256"]:
        raise ValueError("QPY source commitment mismatch")
    return qpy.load(io.BytesIO(raw))[0]

def prefix(c):
    if not 1 <= c.num_qubits <= CAP or len(c.data) > 2048:
        raise ValueError("outside bounded circuit domain")
    if c.layout is not None or c.num_parameters:
        raise ValueError("layout/permutation or symbolic parameters unsupported")
    unit = QuantumCircuit(c.num_qubits)
    unit.global_phase = c.global_phase
    measured = []
    for ins in c.data:
        name = ins.operation.name
        qs = [c.find_bit(q).index for q in ins.qubits]
        if name == "barrier":
            continue
        if name == "measure":
            measured.append([qs[0], c.find_bit(ins.clbits[0]).index])
            continue
        if measured or ins.clbits or name in {"reset", "delay", "initialize"}:
            raise ValueError("not a static unitary prefix")
        unit.append(ins.operation, qs)
    if len({q for q, _ in measured}) != len(measured) or len({b for _, b in measured}) != len(measured):
        raise ValueError("repeated terminal measurements")
    return unit, sorted(measured)

def scalars(v):
    return [[float(x.real), float(x.imag)] for x in v]

def matrix_check(a, b):
    ua, ma = prefix(a)
    ub, mb = prefix(b)
    if a.num_qubits != b.num_qubits or a.num_clbits != b.num_clbits or ma != mb:
        return {"status": "FAIL", "reason": "measurement/wire mapping mismatch",
                "source_map": ma, "emitted_map": mb}
    A, B = Operator(ua).data, Operator(ub).data
    overlap = np.vdot(A, B)
    phase = overlap / abs(overlap) if abs(overlap) > TOL else 1+0j
    error = float(np.max(np.abs(A - B / phase)))
    r = {"status": "PASS" if error <= TOL else "FAIL", "max_error": error,
         "tolerance": TOL, "global_phase": scalars([phase])[0], "source_map": ma,
         "emitted_map": mb, "witness": None}
    if error > TOL:
        # Fixed test set includes all basis states and pairwise coherent sums.
        n = len(A)
        vectors = list(np.eye(n, dtype=complex))
        vectors += [(vectors[i]+vectors[j])/np.sqrt(2) for i in range(n) for j in range(i+1,n)]
        best = min(vectors, key=lambda x: abs(np.vdot(A@x, B@x))**2)
        r["witness"] = {"input_little_endian": scalars(best),
                        "source_output": scalars(A@best), "emitted_output": scalars(B@best),
                        "output_fidelity": float(abs(np.vdot(A@best, B@best))**2)}
    return r

def native(a,b):
    def convert(c):
        unit,_ = prefix(c)
        ops = []
        for i in unit.data:
            name = i.operation.name.upper()
            if name not in {"X","Y","Z","H","S","T","CX","CZ","SWAP"}:
                raise ValueError("gate outside existing native comparer")
            ops.append(Operation(name,tuple(unit.find_bit(q).index for q in i.qubits)))
        # Native ordering is MSB-first; same index reversal on both sides preserves equivalence.
        return Program(c.name,1,"statevector",0,c.num_qubits,c.num_qubits,c.name,tuple(ops),None,True)
    try:
        return comparison_result(compare(convert(a),convert(b),"global-phase",TOL))
    except ValueError as exc:
        return {"status":"UNSUPPORTED","reason":str(exc)}

def projection(c):
    unit,_ = prefix(c)
    flat = transpile(unit, basis_gates=["u3","cx"], optimization_level=0, seed_transpiler=0)
    # QASM 2 omits global phase; operation criterion permits this loss only.
    text = qasm2.dumps(flat)
    back = qasm2.loads(text)
    if not Operator(unit).equiv(Operator(back), atol=TOL, rtol=0):
        raise ValueError("QASM2 projection failed independent check")
    return text

def direct(kind, left, right):
    try:
        if kind == "qcec":
            from mqt.qcec import verify
            return verify(left,right, timeout=5,nthreads=1,parallel=False,max_sims=16,seed=0,
                          numerical_tolerance=qcec.NUMERICAL_TOLERANCE,
                          fidelity_threshold=qcec.FIDELITY_THRESHOLD).json()
        from pyzx import Circuit
        return {"verified":Circuit.from_qasm(left).verify_equality(
            Circuit.from_qasm(right),up_to_swaps=False,up_to_global_phase=True)}
    except Exception as exc:
        return {"error":type(exc).__name__+": "+str(exc)}

def direct_bounded(kind, left, right):
    started = time.monotonic()
    try:
        result = subprocess.run([sys.executable,__file__,"--direct",kind,str(left),str(right)],
                                capture_output=True,text=True,timeout=12,check=True)
        value = json.loads(result.stdout)
    except (subprocess.SubprocessError,ValueError) as exc:
        value = {"error":str(exc)}
    return {"result":value,"seconds":time.monotonic()-started}

def check(a,b,folder):
    started=time.monotonic()
    result={"oracle":matrix_check(a,b),"native":native(a,b)}
    folder.mkdir(parents=True,exist_ok=True)
    try:
        paths=[]
        for tag,c in (("source",a),("emitted",b)):
            text=projection(c)
            p=folder/(tag+".qasm")
            p.write_text(text+"\n")
            paths.append(p)
        refs=tuple("sha256:"+digest(p.read_bytes()) for p in paths)
        result["projection"]={"source":paths[0].read_text(),"emitted":paths[1].read_text(),
                              "sha256":refs,"scope":"unitary prefix only, global phase omitted"}
        result["qcec"]=qcec.evaluate(*paths,criterion=qcec.NUMERICAL_GLOBAL_PHASE_CRITERION,
                                    source_refs=refs,created_at=STAMP,timeout_seconds=5,
                                    memory_limit_bytes=BUDGET)
        # Existing PyZX adapter requires full identity terminal measurement. Add
        # test-only dummy maps to both unitary projections, not original measurement maps.
        zxpaths=[]
        for tag,p in zip(("source","emitted"),paths):
            z=folder/(tag+"-zx.qasm")
            width=a.num_qubits
            circuit=qasm2.loads(p.read_text())
            measured=QuantumCircuit(width,width)
            measured.compose(circuit,inplace=True)
            measured.measure(range(width),range(width))
            z.write_text(qasm2.dumps(measured)+"\n")
            zxpaths.append(z)
        zrefs=tuple("sha256:"+digest(p.read_bytes()) for p in zxpaths)
        result["pyzx_projection"]={"text":[p.read_text() for p in zxpaths],"sha256":zrefs}
        result["pyzx"]=pyzx.evaluate(*zxpaths,criterion=pyzx.GLOBAL_PHASE_CRITERION,
                                    source_refs=zrefs,created_at=STAMP,timeout_seconds=5,
                                    memory_limit_bytes=BUDGET)
    except (ValueError,RuntimeError) as exc:
        result["projection_error"]=str(exc)
    result["gate_seconds"]=time.monotonic()-started
    # Require explicit E7Q route agreement; an inconclusive route is not a pass.
    statuses=[result["native"]["status"]]
    for key in ("qcec","pyzx"):
        if key in result:
            statuses.append(result[key]["payload"]["outcome"]["status"])
    result["gate"]="PRESERVED" if result["oracle"]["status"]=="PASS" and "PASS" in statuses and "FAIL" not in statuses else (
        "VIOLATED" if result["oracle"]["status"]=="FAIL" else "UNDETERMINED")
    if "projection" in result:
        result["direct_qcec"]=direct_bounded("qcec",*paths)
        result["direct_pyzx"]=direct_bounded("pyzx",*paths)
    return result

def cases():
    from qedcbench.grovers.qiskit.grovers_kernel import GroversSearch
    from qedcbench.amplitude_estimation.qiskit.ae_kernel import AmplitudeEstimation
    from qedcbench.quops.quops_benchmark import get_circuits
    cs,info=get_circuits(4,2,max_circuits=2,num_mirrors=2,seed=0)
    for name,c in cs["4"].items():
        if name not in {"c1_m1_br","c1_m1_rr"}: continue
        yield "quops-"+name,c,{"width":4,"depth":2,"zeta":1,"seed":0,"target":info["targets"][name]}
    for item in (0,):
        yield "grover-"+str(item),GroversSearch(2,item,1,False),{"width":2,"marked":item,"iterations":1,"shim":False}
    for a in (0.5,):
        c=AmplitudeEstimation(1,2,a).decompose().decompose().decompose()
        yield "ae-"+str(a),c,{"state_qubits":1,"counting_qubits":2,"amplitude":a,"decompositions":3}

def ideal_probs(c):
    u,mapping=prefix(c)
    probs=np.abs(Operator(u).data[:,0])**2
    distribution={}
    for i,p in enumerate(probs):
        outcome=sum(((i>>q)&1)<<b for q,b in mapping)
        label=format(outcome,f"0{c.num_clbits}b")
        distribution[label]=distribution.get(label,0)+float(p)
    return distribution

def baseline(c,level):
    captured={}
    def observe(circuits,*args,**kwargs):
        result=transpile(circuits,*args,**kwargs)
        captured["options"]=kwargs
        captured["emitted"]=result[0]
        return result
    execute.auto_warmup=False
    execute.backend_exec_options={"optimization_level":level,"noise_model":"default","seed_simulator":17}
    start=time.monotonic()
    with patch.object(execute,"transpile",observe):
        _,result=execute.execute_circuits([c],num_shots=256)
    counts=result.get_counts(0)
    if not counts or "emitted" not in captured:
        raise RuntimeError("QED-C baseline did not execute")
    return captured["emitted"],counts,captured["options"],time.monotonic()-start

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--qedc-root",type=Path)
    parser.add_argument("--output",type=Path)
    parser.add_argument("--replay",type=Path)
    args=parser.parse_args()
    if args.replay:
        report=json.loads(args.replay.read_text())
        checks=[]
        for row in report["cases"]:
            actual=matrix_check(restore(row["source"]),restore(row["emitted"]))
            expected=row["assurance"]["oracle"]
            checks.append({"id":row["id"],"match":actual["status"]==expected["status"] and
                           abs(actual.get("max_error",0)-expected.get("max_error",0))<=TOL and
                           actual.get("source_map")==expected.get("source_map") and
                           actual.get("emitted_map")==expected.get("emitted_map")})
        print(json.dumps(checks))
        if not all(c["match"] for c in checks): raise SystemExit(1)
        return
    if not args.output or not args.qedc_root:
        parser.error("--qedc-root and --output required")
    root=args.qedc_root.resolve()
    head=subprocess.check_output(["git","-C",str(root),"rev-parse","HEAD"],text=True).strip()
    if head!=PIN or version("qedcbench")!="2.0.11" or version("qiskit")!="2.5.0":
        raise RuntimeError("source or edition mismatch")
    import qedcbench.quops.quops_benchmark as source_module
    if not Path(source_module.__file__).resolve().is_relative_to(root):
        raise RuntimeError("import did not resolve to pinned checkout")
    if subprocess.check_output(["git","-C",str(root),"status","--porcelain","--untracked-files=no"],text=True).strip():
        raise RuntimeError("modified QED-C checkout")
    report={"qedc_commit":head,"reported_defect_commit":FIX,"python":platform.python_version(),
            "versions":{k:version(k) for k in ("qedcbench","qiskit","qiskit-aer","numpy","mqt.qcec","pyzx")},
            "cases":[],"scope":"local noisy baseline, pre-score gate on same emitted artifact",
            "criterion":"full static unitary up to global phase plus terminal measurement mapping"}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    for name,c,parameters in cases():
        for level in (1,2):
            ident=f"{name}-L{level}"
            emitted,counts,opts,elapsed=baseline(c,level)
            a=check(c,emitted,args.output.parent/"projections"/ident)
            score=float(metrics.hellinger_fidelity_with_expected(counts,ideal_probs(c)))
            report["cases"].append({"id":ident,"kind":"upstream-kernel","parameters":parameters,
              "level":level,"transpile_options":opts,"seed_transpiler":None,"coupling_map":None,
              "shots":256,"seed_simulator":17,"source":capture(c),"emitted":capture(emitted),
              "baseline_counts":counts,"baseline_seconds":elapsed,"baseline_score":score,
              "assurance":a,"admitted_score":score if a["gate"]=="PRESERVED" else None})
            print(ident,a["gate"],a["oracle"]["max_error"],flush=True)
            args.output.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    # Synthetic phase-only difference has identical computational-basis probabilities.
    d=QuantumCircuit(1,1); d.z(0); d.measure(0,0)
    # Use empty unitary on left for native admission, not unsupported id.
    c=QuantumCircuit(1,1); c.measure(0,0)
    a=check(c,d,args.output.parent/"projections"/"synthetic-phase")
    report["cases"].append({"id":"synthetic-phase","kind":"synthetic-not-QED-C",
                            "source":capture(c),"emitted":capture(d),"assurance":a,"admitted_score":None})
    args.output.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")

if __name__=="__main__":
    if len(sys.argv)>1 and sys.argv[1]=="--direct":
        # Separate direct checker process with memory bound.
        import resource
        resource.setrlimit(resource.RLIMIT_AS,(BUDGET,BUDGET))
        kind,left,right=sys.argv[2:]
        print(json.dumps(direct(kind,Path(left).read_text(),Path(right).read_text())))
    else:
        main()
