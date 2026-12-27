# SPDX-License-Identifier: Apache-2.0
"""Offline IBM import/validation probe; network submission is intercepted."""
import argparse
import hashlib
import inspect
import json
from pathlib import Path
import platform
from unittest.mock import patch
import warnings

import qiskit
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
import qiskit_ibm_runtime as runtime


def identity(cls):
    p=Path(inspect.getfile(cls))
    return {"module":cls.__module__,"qualname":cls.__qualname__,
            "source_sha256":hashlib.sha256(p.read_bytes()).hexdigest(),
            "run_signature":str(inspect.signature(cls.run))}


def probe(cls, kind, mixed, dry, client):
    qc=QuantumCircuit(1,1) if kind=="sampler" else QuantumCircuit(1)
    qc.x(0)
    if kind=="sampler":
        qc.measure(0,0)
        pubs=[(qc,None,32),(qc,None,64 if mixed else 32)]
    else:
        pubs=[(qc,"Z",None,.1),(qc,"Z",None,.2 if mixed else .1)]
    calls=[]
    def intercept(self,*args,**kwargs):
        calls.append({"dry_run":kwargs.get("dry_run"),"execution":"NOT_SUBMITTED"})
        return "intercepted"
    # Local mode; no credential lookup, service constructor or provider job.
    options={"resilience_level":0} if kind=="estimator" else None
    with warnings.catch_warnings(record=True) as seen:
        warnings.simplefilter("always")
        try:
            primitive=cls(mode=AerSimulator(),options=options)
            target=runtime.Executor if client else cls
            method="run" if client else "_run"
            with patch.object(target,method,intercept):
                primitive.run(pubs,dry_run=dry)
            state="REACHED_INTERCEPT" if calls else "UNEXPECTED_RETURN"
            error=None
        except Exception as exc:
            state="REJECTED_BEFORE_INTERCEPT"
            error={"type":type(exc).__name__,"message":str(exc)}
    return {"kind":kind,"mixed":mixed,"dry_run_requested":dry,"state":state,
            "calls":calls,"error":error,"warnings":[str(x.message) for x in seen],
            "validation":"NOT_VALIDATED","execution":"NOT_SUBMITTED","retrieval":"NOT_RETRIEVED"}


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--edition",choices=["0.50.0","0.52.0"],required=True)
    parser.add_argument("--output",type=Path,required=True)
    args=parser.parse_args()
    if runtime.__version__!=args.edition:
        raise RuntimeError("IBM edition mismatch")
    client=args.edition=="0.52.0"
    pairs=[("top-level",runtime.SamplerV2,runtime.EstimatorV2,client)]
    if client:
        from qiskit_ibm_runtime.server_side import SamplerV2, EstimatorV2
        pairs.append(("explicit-server",SamplerV2,EstimatorV2,False))
    result={"runtime":runtime.__version__,"qiskit":qiskit.__version__,
            "python":platform.python_version(),"routes":[],"provider_jobs":0,
            "scope":"local SDK preprocessing only; interception is not provider dry-run acceptance"}
    for label,sampler,estimator,is_client in pairs:
        route={"import":label,"processing_location":"client" if is_client else "server",
               "sampler":identity(sampler),"estimator":identity(estimator),"cases":[]}
        for kind,cls in (("sampler",sampler),("estimator",estimator)):
            for mixed,dry in ((True,False),(False,True),(False,False)):
                route["cases"].append(probe(cls,kind,mixed,dry,is_client))
        result["routes"].append(route)
    args.output.parent.mkdir(exist_ok=True,parents=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n")

if __name__=="__main__":
    main()
