# TII-02 phase 1 — internal observed pilot, not acceptance

**Status: incomplete / operational non-regression gate NOT MET.** Owner-approved positioning is a hypothesis; no independent reproduction or commercial validation. Exact preregistration commit `404f64ef22a5622754bfd24632e73bde7018ec8c`, harness `a501d5c34cad9ed6f569df1b1453fd667c99f96e`, environment amendment `fa5514c49200a20f6c9c999f98a4b53ad38f6e27`. #100 remains untouched, VQ-01 independent.

## Execution evidence
Local shell Python 3.12.16; Linux 6.18.64 x86_64 glibc2.41, OS reports 9 logical CPUs; CPU model unavailable via lscpu. QED-C 2.0.11 checkout exact clean tracked commit `8e010fecf3e03ca8056c554a5a38ca7a49d0e7b3`, Qiskit 2.5.0, Aer 0.18.4, NumPy 2.5.5, QCEC 3.9.0, PyZX 0.10.6. Reused existing same-host replay venv, not a fresh environment nor external reproduction. Local editable package metadata reports old local E7Q commit 626a1e0..., but imported E7Q source was explicitly isolated by PYTHONPATH to main archive 81ff7fb...; local parent-to-main source diff only additive provider_outcomes.py, not used here. Confirmed E7Q QCEC blob at exact reviewed remote head matches archived main blob `1630dafed407af257a06b1554ddfb7a4b476724a`; TII-01 run.py blob and requirement lock matched remote. Runner blob `ea384560729c3559634d5a073d214cd3a9f19837`; runner SHA256 `aaa9f60110c5820f75e8495e43675a973e261156db61ead53c0846df6ecec7cb`; TII-01 run.py SHA256 `abc09b49d0e89d858dfbd83e5baec4806b78bda3b3959427f01172a0ba1fb41f`. Full freeze and CPU/platform observations in raw JSON. Actual commands (from isolated benchmark directory structure):
```sh
PYTHONPATH=/path/to/archived-main/src timeout --kill-after=5s 240s /path/to/venv/bin/python -B benchmarks/tii02/run_phase1.py --qedc-root /path/to/qedc --output phase1-initial.json
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONPATH=/path/to/archived-main/src timeout --kill-after=5s 240s /path/to/venv/bin/python -B benchmarks/tii02/run_phase1.py --qedc-root /path/to/qedc --output phase1-corrected.json
```
Both exited 0 (harness completed; not semantic PASS). Initial run omitted inherited thread settings: all checker calls non-PASS despite 7 preserved/1 refuted by reference. Raw report retained. Corrective full rerun fixed only inherited thread settings, not criteria, memory, cohort or per-check deadline; not independent. No retries beyond this.

| prospective fixed case | Hellinger | matrix | B direct QCEC | C wrapped QCEC | C score admitted |
|---|---:|---|---|---|---|
| QUOPS seed1 BR L1 | .9375 | PASS | PASS | BLOCKED | no |
| QUOPS seed1 BR L2 | .9336 | PASS | PASS | BLOCKED | no |
| QUOPS seed1 RR L1 | .9336 | PASS | PASS | PASS | yes |
| QUOPS seed1 RR L2 | .9219 | PASS | PASS | BLOCKED | no |
| Grover marked1 L1 | .9727 | PASS | PASS | BLOCKED | no |
| Grover marked1 L2 | .9727 | PASS | PASS | PASS | yes |
| AE .25 L1 | .9802 | PASS | PASS | BLOCKED | no |
| AE .25 L2 | .5856 | FAIL | FAIL | BLOCKED | no |

The prospective—not prevalence-sampled—cohort had 7 preserved, 1 refuted. AE L2 max aligned entry difference 0.8660254; witness fidelity 1.515e-35. Selected QUOPS seed1 variants and Grover marked1 remained preserved. A reports all eight numerical observations without semantic admission (one compromised); B would admit seven and refute one; C would admit two and withhold six (five preserved, one violated). C's six remaining outcomes are **deadline BLOCKED**, not wrong-equivalence decisions or refutations. It did not independently detect the AE violation on this run; the bound oracle and direct-QCEC control did. Zero compromised scores admitted for B or C, but C loses five valid admissions relative to B: the provisional non-regression gate NOT MET. Keep scores as raw diagnostic observations, not admitted results. No general accuracy, defect prevalence or detection-superiority claim. No new Grover reproduction.

## Measured times — one pass, no calibrated comparisons
Initial report wall 72.225 s; B total 31.195 s / median 3.918 s; C total 36.124 s / median 5.022 s; all checker calls non-PASS. Corrected report wall 75.076 s; baseline total .546 s, shared verified projection .931 s, separate reference oracle .297 s; B direct wall total 32.062 s, median 3.916 s; C wrapped wall total 38.517 s, median 5.036 s; paired median C minus B .869 s; aggregate baseline + projection + checker B 33.539 s vs C 39.994 s. These exclude separate collection/receipt serialization overhead, are not end-to-end operational cost or a meaningful efficiency acceptance measurement because six C timeouts differ from B domain outcomes. Direct worker has 12 s parent limit with 5 s backend timeout while C parent limit includes startup at 5 s; this difference is a measured operational configuration issue, not an algorithmic QCEC comparison. No relaxation, no causal attribution to startup without profiling; repeated cold/warm timing and isolation-preserving worker/caching controls remain pending.

## Evidence commitments
Both gzip files are complete run-produced JSON. Decompress with gzip -dc.
- phase1-initial.json.gz: compressed SHA256 `1edeae698122ad8562f2125eeba59db518b083d1fb1bba6a1290af64fae38e99`, raw `8557bc95103fcb1c09bc9dc651a52e3233915bffad73fa4ea14038d25adf1c98`.
- phase1-corrected.json.gz: compressed SHA256 `09967877bc14b2e2ea238dce5ed093164cb737dc984d65aa8b4343f9807063c3`, raw `6544dfa13034b37bfa3b87aaaf2f6e0f6ed6ca4fa407ab3b67728da7ee2298d9`.

Raw reports retain source/emitted QPY, digests, counts, maps, transpile arguments, verified unitary projections, oracle witness, raw B/C outcomes and receipt. C assessment source refs bind the projected QASM, not independently authenticated original-QPY custody; row-level associations must not be conflated with a cryptographic end-to-end receipt. A ordinary QED-C logs capture is limited to console and actual baseline counts/score; the shared transparent transpile capture is instrumentation, not evidence that native QED-C logs retain exact circuits. B gets the same capture. Phase 1 does not measure provenance usefulness; future matched auditor tasks must include competent B with complete logging. No byte-only hash can prove truth or authenticate a self-consistent forgery. Phase 2 hostile fixtures, independent human auditor tasks, external TII-01 re-execution and repeated WP3 optimization experiments remain OPEN. No full repo test suite/CI asserted, no commercial assurance, release, merge, or paid hardware job.

**Decision:** continue TII-02 under the approved claim-admission concept but do not promote performance or operational assurance. First investigate parent deadline/startup overhead and design isolation-preserving, resource-bounded evaluation with matched end-to-end limits; pre-register new changes before a follow-on run. Direct QCEC already detects the prospective violation. C's fail-closed withholding behavior is evidenced, incremental usefulness over B remains unvalidated. Independent review needed.
