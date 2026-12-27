# E7Q-TII-01 — bounded conventional assurance candidate

Builder: Codex / owner-authorised issue #99; branch milestone/e7q-tii-01;
base 81ff7fb01745450ee533bbebdfd203ab691d5001. Next gate: evidence review.
No existing open PR is superseded. No release, merge, or paid execution.

## Alignment before implementation

Read AGENTS, GOVERNANCE, CONTRIBUTING, GGM alignment/build/handoff,
ECOSYSTEM_DIRECTION, KERNEL_ALIGNMENT and IR build plan. Read the owner
intent from GGM and central onboarding (Git blob IDs
48c3105ac56076314c7599cc2ee23e59ab14e4e3 and
f87c01ffe3f8a518f53bf5ea193d3a81be94d085). These are onboarding pins, not
mathematical law dependencies. Do not copy private source.
New planning uses supplied v0.15-experimental-MSC1 canonical reference
SHA-256 5b1e9913cf24b80612f81014b8cc7efc7574d43402a2a188a17daa096c0c621a;
implementation remains at repository's v0.12.1/RGP2 pin. No repin.
Retain existing native, QCEC, PyZX, provider and IR contracts, identifiers,
proofs, evidence and APIs. Adapt additively through a separate experiment
and outcome vocabulary; replace/retire nothing. EEC-Q, SF, CFS and RGP
retain their existing experimental dispositions; WPC/REC/MSC not invoked.
EEC coefficients are not amplitudes, probabilities or evidence weights.
Source vs representation, explicit preservation/loss, criterion-bound
equivalence, ordered receipts and bounded claims are operational here;
not full kernel/profile conformance.

## Geometry-Native Intent Check / future Q-N2 obligation

This is external conventional quantum engineering, not geometric discovery.
No native entity, law or GGM theorem is asserted; Gate A and Gate B not
requested or achieved. Independent Civilisation Test and Foundational
Feasibility Principle remain unaffected: provider semantics cannot dictate
GGM ontology. A future bridge must pin admitted GGM laws, specify domain,
source and target operations, a correspondence map and independently checked
commuting operation law, with limitations and projection-disabled native
meaning. Retain the QED-C source/emitted pair and its witness as a negative
control; the bridge must not identify the two if their quantum operations
differ. Equal distributions on even every computational basis input are
insufficient: I and Z have identical basis probabilities, but differ on
|+>. No provider interface or quantum result can promote GGM research.

## Cohort and gates

QED-C v2.0.11 tag 8e010fecf3e03ca8056c554a5a38ca7a49d0e7b3; upstream
doc/docs/release_notes.md records erroneous level 2 with Qiskit 2.5 and
default noisy basis. Sample small kernel inputs, not an exhaustive suite.
A: actual QED-C execute_circuits (local Aer) with transparent capture of
transpile call; B: gate same emitted circuit before any score is admitted;
C: direct backend checker results separate from E7Q wrappers; D: deliberate
alteration, explicitly synthetic. Preserve QPY bytes and readable operation
representations, basis, layout, measurement map, parameters, versions,
raw verdicts, runtimes and numerical witness. No hardware truth inferred.
The criterion is static noiseless unitary up to a single global phase on
the same logical wires plus unchanged terminal measurement map; no
ancilla, layout permutation or dynamic operations admitted. Non-PASS
withholds score. No comparison of sampled distributions as proof.
Replay from stored source/emitted bytes is distinct from recompilation,
and another run on the same host is not independent external review.
If no documented drift is detected or receipts add no useful provenance
beyond direct logs, the claimed incremental benefit fails this gate.

## Interface and admission fixture boundary

IBM Runtime 0.50.0 and 0.52.0 run in separate dependency environments.
The same top-level imports resolve to the actual classes, with class module,
source digest and run signature recorded. Intercept the last SDK boundary
locally; mixed shots/precision may warn and reach it in 0.50.0, but must reject
in 0.52.0. Explicit server-side imports are also probed in 0.52.0.
Reaching interception with dry_run=True is not DRY_RUN_ACCEPTED: no provider
performed validation. All cases remain NOT_SUBMITTED and NOT_RETRIEVED.
ProviderOutcome is an additive independent-axis vocabulary, not a provider
adapter or a migration of existing results.

OpenQASM source edition spec/v3.1.0 at
c717508162a0eac892fa32134716fe77a284e835, separately openqasm3 AST
distribution 1.0.2 and Python >=3.11. The source spec types.rst defines
uninitialised classical variables as undefined. Requiring explicit version
declarations and rejecting undefined reads are proposed E7Q admission
rules, not claims that all such programs are syntactically invalid.
Unsupported valid calibration/timing/include forms remain distinguishable.
Fixture source includes CRLF and trailing whitespace; bytes and digest must
survive rejection. Manifest checks do not constitute parser implementation
or semantic conformance. Existing limited OpenQASM import is unchanged.

## Reproduction commands

Install into an isolated Python >=3.11 environment using its corresponding
requirements lock in this directory (see benchmark directory), and install
the exact QED-C checkout and this E7Q checkout editable.
Run from E7Q root with OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1:

    python benchmarks/tii01/run.py --qedc-root /path/to/qedc --output /tmp/tii/report.json
    python benchmarks/tii01/run.py --replay /tmp/tii/report.json
    python -m pytest -q tests/test_tii01_contracts.py

For IBM use separate venvs with corresponding pinned lock, then:

    python benchmarks/tii01/ibm_fixture.py --edition 0.50.0 --output /tmp/ibm50.json
    python benchmarks/tii01/ibm_fixture.py --edition 0.52.0 --output /tmp/ibm52.json

The baseline executes actual local QED-C noisy simulator calls; the score
is a common QED-C Hellinger fidelity against the ideal source distribution,
not a complete QUOPS shape/MCFE or official benchmark score. No hardware job.
The gate withholds this score, not the baseline simulator execution itself.
The oracle uses full small complex unitaries; existing native gate-domain
limitations are preserved; QASM2 projection is independently checked before
QCEC/PyZX. Direct checker control uses matched projected operation, with
no implication that E7Q invented either checker's algorithm.
