# TII-02 matched overhead correction — internal evidence

Protocol/launcher published before measurements: `73deec3284a06f5ca6b3356c0cd31a803f3b8ade`. Previous corrected run: `2e008be2cc348310f15385d369e0a8b8f03bdc86`. Prior failed/blocked runs retained. Same fixed cohort and arm ordering, one attempt, 40.700 s benchmark elapsed, exit 0. No hardware or provider calls, no core change. Local isolated archived source verified against published blobs: QCEC `1630dafed407af257a06b1554ddfb7a4b476724a`, phase-1 runner `ea384560729c3559634d5a073d214cd3a9f19837`, TII-01 runner `92ce6c8f55214f4390a20a9a2d95447e749631a0`, launcher `2d99e3d875e0e26b17ee240ef9b1f4f701936cf6`. QED-C tracked tree clean, exact checkout `8e010fecf3e03ca8056c554a5a38ca7a49d0e7b3`; Python 3.12.16, QED-C 2.0.11, Qiskit 2.5.0, Aer 0.18.4, QCEC 3.9.0, PyZX 0.10.6; complete freeze in report.

## Matched outcomes

| Pair | Oracle | Direct B | Wrapped C | B seconds | C seconds | Score admitted |
|---|---|---|---|---:|---:|---|
| QUOPS BR L1 | PASS | PASS | PASS | 5.026 | 1.942 | yes |
| QUOPS BR L2 | PASS | PASS | PASS | 4.190 | 0.732 | yes |
| QUOPS RR L1 | PASS | PASS | PASS | 2.813 | 0.741 | yes |
| QUOPS RR L2 | PASS | PASS | PASS | 3.016 | 0.539 | yes |
| Grover L1 | PASS | PASS | PASS | 3.781 | 0.450 | yes |
| Grover L2 | PASS | PASS | PASS | 4.419 | 1.215 | yes |
| AE 0.25 L1 | PASS | PASS | PASS | 3.726 | 0.570 | yes |
| AE 0.25 L2 | FAIL | FAIL | FAIL | 3.624 | 0.505 | no |

8/8 projection commitment pairs and baseline scores match previous corrected run. Fresh matrix reference and both arms agree 8/8; seven preserved admitted, one altered refuted and withheld, zero compromised admitted and zero preserved wrongly withheld. Previously C 2 PASS, 6 BLOCKED (five preserved withheld, one altered withheld without C refutation); now no BLOCKED.

| Arm | Old median / total s | New median / total s |
|---|---:|---:|
| B | 3.916 / 32.062 | 3.753 / 30.595 |
| C | 5.036 / 38.517 | 0.651 / 6.694 |

C median 87.1% lower and total 82.6% lower. All C receipts record parent monotonic wall deadline, 5 s; 2,147,483,648 bytes requested/effective/soft/hard via POSIX RLIMIT_AS; all enforced, all 8 workers reaped. C worker wall time max 1.937 s. Native checker config unchanged (numerical tolerance, fidelity threshold, 1 thread, parallel false, 16 simulations, seed 0). B still has 5 s backend and 12 s outer bound. Different startup and resource accounting mean B vs C is **not** a calibrated overhead or speed advantage comparison.

## Bootstrap diagnostic

Fresh subprocess each, simulated spawn import via runpy.run_path(..., run_name="__mp_main__"): original entrypoint 2.698 s and loads Qiskit/NumPy/QED-C/runner; corrected 0.020 s, none loaded. This supports avoidable main-script import overhead, not a complete attribution of elapsed difference. The launcher fixes this benchmark caller; general applications with heavyweight top-level imports may still pay startup cost. No protected QCEC code modification or resource relaxation.

## Replay and tests

Same-host stored-reference and receipt replay 8/8 (not checker re-execution). Focused QCEC regression tests 43 passed / 7.94 s; includes resource exhaustion, lowered soft/hard limit, timeout/reaping, backend errors and verdict mapping. Test file blob matched published `988724bc13236af855e228c5b221426f8a5d5a1c`; used archived source via PYTHONPATH and disabled pytest project pythonpath override. No full repo suite or independent clean-host reproduction. Prior environment reused.

Reproduction commands from repository root with pinned environment (`PY` points to its Python; QEDC is exact checkout):
```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONPATH="$PWD/src" PYTHONDONTWRITEBYTECODE=1
timeout --kill-after=5s 240s "$PY" -B benchmarks/tii02/run_overhead.py --qedc-root "$QEDC" --output overhead-corrected.json
timeout --kill-after=5s 90s "$PY" -B benchmarks/tii02/replay_phase1.py overhead-corrected.json --output overhead-replay.json
timeout --kill-after=5s 90s "$PY" -B -m pytest -q -o pythonpath= tests/test_ir_qcec.py
```
Profile command string and stdout/stderr are in bootstrap-profile.json (invoke Python -B -c with the command and each entrypoint path in sequence).

Evidence SHA-256:
- report uncompressed: `ed8f0f417ea13d61ccb64e480e869b4e02ed5713b203da0d70223451120ef582`
- deterministic gzip: `7cd98d09ab6dce155a2bfb51907394aef4763ecf7316aae9d566085c02ef3824`
- replay: `0a192ee3f5851c41490e9fadd19d19c3c6fbde142c82bdfb981d412545a5b435`
- profile: `f39cef6ebf0a966d4c9be2dd6a0bcdea2e38ded498a466bcb883e1c26b300f5c`

## Maximum admissible claim

Internal, corpus-bounded resolution of benchmark spawn startup timeouts without relaxing verification/resource limits. No greater detection power than direct QCEC, no calibrated speed advantage, no independent replication, no auditor usefulness or commercial/certification claim. TII-02 reviewer utility, tamper controls, repeated/calibrated timings, wider cohort and external scrutiny remain open. VQ-01 independent. PR remains draft/unmerged.
