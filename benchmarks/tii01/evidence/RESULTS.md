# E7Q-TII-01 — bounded observed results

Status: **candidate demonstrated; review and acceptance open**.
Baseline main 81ff7fb01745450ee533bbebdfd203ab691d5001.
Harness tree 045db30564929a89ff3bd00a579fc6f8536d3751, published
commit 09001f9d9a58f66cf9dd7f7daa4b1c5c751170fa.
QED-C commit 8e010fecf3e03ca8056c554a5a38ca7a49d0e7b3 (2.0.11);
reported defect commit 186324434c2745422af683636cbb64af283bac0f.
Qiskit 2.5.0, Aer 0.18.4, QCEC 3.9.0, PyZX 0.10.6, Python 3.12.16.
Complete resolved versions in requirement locks. No paid or remote hardware.

| Case | Opt | QED-C baseline Hellinger fidelity | QCEC | Gate | Added gate seconds |
|---|---:|---:|---|---|---:|
| QUOPS BR | 1 | .9375 | PASS | PRESERVED | 6.657 |
| QUOPS BR | 2 | .1172 | FAIL | VIOLATED | 3.338 |
| QUOPS RR | 1 | .9336 | PASS | PRESERVED | 5.664 |
| QUOPS RR | 2 | .0938 | FAIL | VIOLATED | 8.422 |
| Grover 2q marked 0 | 1 | .9688 | PASS | PRESERVED | 7.821 |
| Grover 2q marked 0 | 2 | .9688 | PASS | PRESERVED | 8.878 |
| AE, a=.5 | 1 | .7994 | PASS | PRESERVED | 9.288 |
| AE, a=.5 | 2 | .1983 | FAIL | VIOLATED | 9.808 |

QUOPS: upstream get_circuits, width 4, depth 2, zeta 1, two circuits/two
mirrors, seed 0, default pauli_frame, selected c1_m1 BR and RR after
exploratory discovery. This is a deliberately enriched counterexample
cohort, not random prevalence estimation. AE one state qubit, two counting
qubits, three upstream decompositions. Grover one iteration, no shim.
All calls use QED-C execute_circuits, actual noisy-simulator default basis
cx,id,rx,ry,rz,sx, layout/routing unspecified, no coupling map or transpiler
seed passed by QED-C, simulator seed 17, 256 shots. Explicit levels 1 and 2.
No Grover drift was reproduced in selected case (also exploratory two-qubit
marked-item variants passed); do not infer absence in other inputs.
Baseline score is the common QED-C Hellinger metric, not official full
QUOPS or AE scores.

All 3 independently matrix-refuted cases withheld; 5/5 matrix-preserved
accepted; all four level-1 cases preserved. Witness fidelities for the three
real altered operations are approximately 4.55e-35, 1.20e-33, 2.41e-32.
An additional synthetic I-versus-Z phase control (basis distributions equal)
is refuted by native E7Q and matrix oracle; not part of QED-C counts.
Direct QCEC agrees on all eight actual pairs. Direct PyZX verifies Grover L1
only; failure to reduce is never refutation. E7Q PyZX: 1 PASS, 4
NOT_ASSESSED, 3 BLOCKED; synthetic BLOCKED. Existing native comparer
does not admit arbitrary rotations in the actual cases. Do not silently
expand its domain. Synthetic QCEC wrapper BLOCKED while direct QCEC refuted;
native supplied the decisive route.

The baseline execution total was 0.390 s, added gate total 59.875 s, median
8.121 s per pair (one campaign, not a statistically calibrated benchmark;
direct checker control timing is separate; no claim of efficient integration).
The evidence includes exact raw QPY source/emission bytes and SHA-256,
transpiler options, source/target phase and measurement mapping, unitary
projection text/hash, raw direct/wrapped checker verdicts, witness vectors,
counts and score admission. QPY is trusted run-produced data, not a general
untrusted format admission path. The files are compressed to preserve the
complete raw JSON; decompress using gzip -dc. Raw JSON SHA-256:
4ba1276a83d47dfb826ad3a749bebb1b4767ef012a87d13a5f26c4c8ff80a3b8.

## Validation

- First fresh venv: 67 focused tests (tii01, equivalence, IR QCEC, PyZX,
  OpenQASM2) passed in 17.62 s before evidence test was added.
- Second fresh venv from lock, same host: 9/9 stored-circuit oracle replay;
  replay_routes.py also matched all 8 decisive QCEC outcomes and synthetic
  native failure, with source commitments verified. See replay.json.
  No independent external reproduction, recompilation, or noisy resampling.
- Second venv: 3/3 final contract/evidence manifest tests passed (0.45 s).
- Licensing boundary and 11 licensing unit controls passed; no protected IR
  code changed. Full repository suite and hosted CI not asserted here.

## IBM and QASM

The observed local 0.50.0 top-level SamplerV2 and EstimatorV2 resolve to legacy
server-side classes; mixed shots/precision warn and reach interception. In
0.52.0 they resolve to executor client-side implementations; mixed values
raise IBMInputValueError before interception. Explicit server_side 0.52.0
routes reject with ValueError. Both editions use Qiskit 2.6.3 in these separate
environments. Homogeneous dry and regular requests reach the intercepted SDK
boundary with the requested dry_run flag. No provider dry-run acceptance,
execution or result retrieval. JSON records exact module, source hash,
signature, warnings and exceptions. OpenQASM fixtures pin spec commit and
AST version separately; expected admission/rejection and source return only,
not an implementation or parser conformance result.

## Maximum admissible claim

Documented level-2 drift reproduced in the selected QUOPS and AE cases,
and E7Q's existing QCEC route plus independent matrix oracle and pre-score
gate detected all three with replayable source-bound witnesses and
recorded runtime. The detection falsifier is not triggered on those cases.
Raw direct QCEC also detects all three. No evidence of greater detection
ability over direct QCEC, no full controlled QED-C log-content/user audit
and no external reviewer. The richer retained provenance is inspectable,
but incremental usefulness, cost-effectiveness and broader product
assurance proposition remain unvalidated. Grover defect reproduction
remains open; no prevalence, hardware fidelity, performance advantage,
independent scientific replication, GGM correspondence, or release claim.
