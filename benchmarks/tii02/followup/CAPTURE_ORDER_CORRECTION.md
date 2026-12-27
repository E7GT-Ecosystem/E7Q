# WP4 prospective capture-order correction

Historical evidence head: `9c5e245a7ed9b5c44b4e456faacf893a5fbc4331`; measured runner blob `48c8777c9553f084d8e00a93b7c96a4caba05cdc`. On that run the two AE counting=3 cases used five qubits, outside the unchanged four-qubit oracle domain. Baseline had returned, but the score expression inside row.update threw before storing captured evidence. Both remain BLOCKED, no score admission; original raw source/emitted/console bytes missing. No reconstruction or selective historical retry. Historical WP4 remains 14/16 assessed; old report and protocol unmodified.

New runner changes only prospective capture/control sequencing:
- Record task metadata and generation state before generation; retain console in finally.
- Capture source and checkpoint before baseline; record acquired baseline metadata and emitted QPY; checkpoint the pair before calling domain-dependent ideal-score calculation.
- If an exception occurs, retain acquired fields, explicit BLOCKED reason, set both admissions false and score_published null; do not fabricate unacquired emissions or a score.
- Preserve B/C checker logic, domain cap, numerical criterion, seeds, deadlines, memory, worker lifecycle, task cohort and historical data. No production path change. Extra checkpoints are outside checker elapsed timing, but future overall wall times may differ. This is not a guarantee of persistence through arbitrary process kill or failed storage; checkpoint writes use existing report writer.

Focused four-test regression using real Qiskit QPY capture/restore and real bounded ideal-score function, with a mocked baseline (no new QED-C kernel execution):
1. Synthetic five-qubit pair persists both commitments, baseline counts/options/log before score rejection; both arms fail closed; no score.
2. Baseline exception retains source checkpoint and does not invent an emitted circuit.
3. In-domain ideal score remains 1.0; no premature claim admission.
4. Emitted serialization exception retains acquired baseline metadata and source, no emission or score invented.

Command (same author host, archived isolated source, pinned Python 3.12.16 environment):
```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONPATH="$PWD/src" PYTHONDONTWRITEBYTECODE=1
timeout --kill-after=5s 90s python -B benchmarks/tii02/followup/test_capture_order.py -v
timeout --kill-after=5s 90s python -B -m pytest -q -o pythonpath= tests/test_ir_qcec.py
```
Focused regression 4/4 PASS; raw log in evidence. Existing QCEC regression 43/43 PASS (7.17 s), raw log in evidence. Licensing boundary PASS (declared scope only; no rights certification; local unchanged repository). No full cohort replay, independent host, production admission or fresh CI. For a future prospective WP4 execution, run the **whole** preregistered follow-up matrix at the corrected exact head, separate report and digest, not a selective five-qubit rerun. WP5 historical reproduction uses the historical head unchanged; see OPERATOR_ADDENDUM.md.
