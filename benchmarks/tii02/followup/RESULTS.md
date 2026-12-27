# TII-02 follow-up WP1–WP5 — internal results

Adversarial review on reviewed head 28f7c8d9866a5f4f7fe1dace31f88eaee60b88c4 recorded in PR conversation (comment 8125113610). CONDITIONAL_PASS internal feasibility only; original C 6/8 BLOCKED and lost five preserved admissions, retained as negative result; narrow spawn fix restored concordance, not general readiness. Protocol and scripts committed before measurement at 4ce27a1455a1160c3a9464d7cf5168a52944041b. Reviewer/operator request comment 8125183316. No merge, provider/hardware, protected IR, VQ-01 change or release.

Exact published/source-verified blobs: experiment.py 48c8777c9553f084d8e00a93b7c96a4caba05cdc, tamper.py f982298a86bcdaf81664710df77c7966942c274c, reviewer_packets.py ad14a272925aae735e43d7d184f1b401e4d6124d, unchanged QCEC 1630dafed407af257a06b1554ddfb7a4b476724a. QED-C tracked tree clean at 8e010fecf3e03ca8056c554a5a38ca7a49d0e7b3; same author host, archived isolated source (not a fresh exact Git checkout), Python 3.12.16; thread pins and full dependency freeze in report. Editable E7Q freeze points to historical local checkout, actual imported source is isolated PYTHONPATH as in previous run. No kernel repin/profile adoption.

## WP1 — expected controls met; not a production gate
22/22 expected outcomes: 8/8 unmodified semantic checks accepted, 13/13 malicious fixture mutations rejected, metadata-only rewrite correctly not rejected by semantic validation (changed row). Rehashed false config, stale refs, missing verdict, resource claim and forged PASS+score rejected; altered witness, maps, circuit substitution and digest mismatch rejected. This benchmark uses the bounded matrix oracle and same-host exact deterministic witness replay. No cryptographic authentication from self-digests; input report pinned to trusted original SHA, although the metadata mutation experiment only checks changed-row equality, not a separate externally authenticated full-report mutation. No inference that production E7Q itself rejects all these attacks; prior replay unchanged. Compare both B and C tamper handling in actual independent reviewer trial; WP1 is fixture validation only.

## WP2 — packet preparation, external outcome OPEN
16 task packets (8 underlying cases x 2 formats). Identical ordinary evidence in both, structured arm adds receipt. Both include actual direct and wrapped raw observations, worker/config logs, projection bytes/commitments, source/emitted QPY, maps, scores and baseline logs. Oracle and published admission omitted. Format difference visible and cases public, not a truly blinded trial; historical outcomes can be looked up. Pilot only. No unseen tamper packet trial, independent allocation, reviewer responses, external task accuracy/time or incremental utility estimate yet. Independent request posted; no appointed individual or response. Full confirmatory design and threshold preregistered. No auditor usefulness claim.

## WP3 — internal bounded matched repeated timing target met
One run, 43.493 s total including repeat and prospective cohorts, command exit 0. Two repeats of eight stored pairs, not fresh transpilation. B direct MQT in its own spawn target, C unchanged adapter; 5 s parent monotonic/5 s backend, 2 GiB address-space limits, one thread/16 simulations/nonparallel/seed0, equal criterion/tolerances. Both fresh processes, possibly warm OS cache; distinct lifecycle implementation, no external load/CPU isolation, process startup not separately profiled in this run. Alternating order across tasks, same order per pair across two repeats. Not a calibrated universal estimate.

| Repeat cohort | B | C |
|---|---:|---:|
| Decision agreement with oracle | 16/16 | 16/16 |
| PASS | 14 | 14 |
| FAIL | 2 | 2 |
| BLOCKED | 0 | 0 |
| Resource limits and reaped | 16/16 | 16/16 |
| Median elapsed s | .566 | .645 |
| Max elapsed s | 1.163 | 1.097 |
| Total elapsed s | 10.164 | 10.613 |
| Population SD elapsed s | .203 | .192 |

Paired median C-B .0448 s; C faster 6/16; shared reference total .426 s, projection 1.177 s. C admits all 14 preserved, no compromised, no preserved B-pass wrongly withheld. No efficiency advantage claim: C total slightly higher. Neither caching, persistent workers, tiering, concurrency nor general resource pressure tested; original #101 obligations remain open.

## WP4 — partial, two declared cases blocked (no selective retry)
16 preregistered prospective pairs, 14 assessed, 12 PASS, 2 FAIL, 2 BLOCKED by domain, no compromised admitted and no preserved B-pass wrongly withheld among assessed; 14/14 B/C/oracle concordance, 14/14 resource/reap recorded for each arm. Not 16/16 detection. All four new Grover cases preserved, no general defect-absence claim.
- QUOPS RR s2 depth2 L2: baseline Hellinger 0.9023437500000002; matrix max deviation 1.9744751202257482, witness fidelity 2.4986255542731643e-33; direct and wrapped FAIL; withheld.
- AE counting2 amplitude .125 L2: baseline Hellinger .604384710576689; matrix max deviation .9354143466934853, witness fidelity 2.2541459095261055e-33; both FAIL; withheld.
- AE counting3 amplitude .75 L1/L2: actual constructor adds objective qubit (1 + 1 + 3 = 5), exceeds 4-qubit oracle cap. Both BLOCKED before checker; no publication. Planning mistake: selected a five-qubit circuit. Further evidence defect: baseline was called but score calculation raised before row.update committed captured fields, so source/emitted/console for the two blocked cases not retained; only exact task IDs/reason and withheld status. Do not silently reconstruct missing artifacts or rerun only those cases. Fix forward capture ordering in a separately reviewed future runner; not a complete source-preserving rejection demonstration. No prevalence-sampled cohort, other basis/routing/layout, or wider domain claim.
Fresh 14 measured only: B median .437 s max .853 s total 7.205 s SD .170; C median .604 s max .777 s total 7.965 s SD .117; paired delta median .0304 s; reference .296 s, projection .767 s. C faster 5/14. Timings descriptive only.

## WP5 — external kit prepared, execution unverified
Operator instructions and pinned version lock, source commits, bounded commands, distinct operator/host attestation requested. No second host or external reviewer verified. No complete clean-environment run, offline wheel kit, full repo tests or CI asserted in this follow-up. Prior 43 QCEC tests and stored replay are retained, not new independent evidence. Existing licensing boundary check PASS (exit 0, declared scope only). All internal commands exit 0; experiment completion status is not a pass of all planned cases.

Commands from archived worktree with pinned env, OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONPATH=isolated/src PYTHONDONTWRITEBYTECODE=1:
- timeout --kill-after=5s 240s python -B benchmarks/tii02/followup/experiment.py --qedc-root <pinned-checkout> --prior <decompressed-overhead-report> --output followup.json
- timeout --kill-after=5s 90s python -B benchmarks/tii02/followup/tamper.py <decompressed-overhead-report> --output tamper.json
- python -B benchmarks/tii02/followup/reviewer_packets.py <decompressed-overhead-report> --output reviewer-packets.json
- python scripts/check_licensing_boundary.py --root <local-unchanged-repo>

Digest commitments (SHA-256):
- followup.json: 09cf902240d3745feb3203db8751a80d634ae1230ffcff0ce33529fb281b93eb
- followup.json.gz: 144a1e50f48290816045cc8104543903ac70d3c873fd9f217465b852a22b3ce1
- tamper.json: b99efbe002569057219a734ee9e34d17c022ed072bac504f401ae18e1cccd1bf
- reviewer-packets.json: 4a5dc11954c49ccb4ae9fa5af6cdd4680d124ba166e78dbfbbb5da9831eae3d8
- reviewer-packets.json.gz: 82761a6477cfae514c7b40c98b657feac245d588c41e0ea513dbeeb4dbf1d56a

Maximum admissible claim: internal corpus-bounded matched verification and pre-score withholding under unchanged limits for 30 assessed observations (16 repeated, 14 fresh), four observed FAILs including two repetitions of the same prior violation, two new distinct violations. Two prospective cases unassessed. Benchmark-only tamper controls. High Hellinger despite altered operation illustrates claim-admission need; direct QCEC equally detects. No greater detection, calibrated commercial performance, auditor utility, authentication, operational readiness, external reproduction, provider semantics, certification or release. TII-02 remains in progress; PR draft/unmerged; VQ-01 independent.
