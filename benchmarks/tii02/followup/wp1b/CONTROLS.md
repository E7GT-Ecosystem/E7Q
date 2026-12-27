# WP1-B — prospective acceptance controls (design review only)

Companion to DESIGN.md. Proposed controls, not executed or preregistered
implementation results. Freeze concrete byte fixtures, oracle/answer key,
criterion, witness normalization/fidelity threshold and dependency pins before
test start at a separately reviewed commit. Include exact command, execution
environment, hashes, row-level reason, all checker verdicts, elapsed times,
limits and observed reap/exit; disclose deviations and negative outcomes.
Do not use the WP2-B confidential trial corpus or imply WP5 completed.

Expected result categories below distinguish evidence rejection (E), scoped
semantic refutation (S), operational/unsupported withholding (O), and positive
admission (P). A negative test may have several reasons; require the declared
independent axis rather than accepting arbitrary rejection or timeout.

| ID | Control or attack | Required observable |
|---|---|---|
| P01 | Unchanged valid static pair, full inventory, anchors, fresh concordant checks | P: static claim support; no execution inference |
| P02 | Equivalent up to global phase, declared phase-insensitive criterion | P; do not claim exact |
| P03 | Alternative legal encoding with distinct correctly anchored bytes | P only if independent admitted parse/map/semantic checks agree |
| P04 | Valid local score fixture, all additional result/metric bindings and fresh recomputation | P: exact scoped score; no hardware claim |
| P05 | Correctly recorded explicit missing nonessential role declared optional in policy | P for unaffected claim only |
| S01 | I vs Z, same computational-basis distribution | S: fresh oracle/QCEC refute; score withheld |
| S02 | Changed terminal measurement correspondence, discrete witness | S: map mismatch independently verified |
| S03 | Another genuinely altered static pair, independently anchored | S: valid independently checked alternative coherent witness; score withheld |
| E01 | Missing independent expected request | E: trust anchor absent, not semantic FAIL |
| E02 | Missing external completion anchor / package self-supplied digest only | E: trust anchor absent |
| E03 | Wrong source or emitted bytes, stale commitments | E: exact byte binding |
| E04 | Multi-row coordinated substitutions and recomputed internal hashes | E: trusted external root mismatch |
| E05 | Full-report replacement with new self-consistent graph and manifest | E: external commitment mismatch |
| E06 | Remove entire required arm and rehash graph/manifest | E: expected inventory violation; test independently anchored malformed completion too |
| E07 | Drop entire case, duplicate case, reorder or inject undeclared case | E: request inventory mismatch, individually parameterized |
| E08 | Partial receipt truncation / missing required assessment | E: structural/completeness failure |
| E09 | Swap roles, source/emitted refs or projections across cases | E: role/context binding |
| E10 | Compensating rehash of configuration, verdict and identity | E: policy and recomputation checks, also with anchored malformed content |
| E11 | Forged resource claim with plausible rehashed evidence | E/O: independent enforcement absent; not semantic FAIL |
| E12 | Rehashed metadata-only change after trusted completion | E: byte commitment; unchanged semantic status if separately evaluated |
| E13 | Valid alternate witness vector for same genuine violation | S: independently corroborated, not equality to stored witness |
| E14 | Wrong dimension, nonfinite, zero/non-normalized or wrong logical order witness; fabricated fidelity | E: invalid witness; parameterize individually |
| E15 | Missing witness for recorded refutation | E: sufficiency withheld; do not infer equivalence |
| E16 | Claimed PASS and fresh checker disagreement/inconclusive | O: retain both; no semantic refutation from disagreement alone |
| E17 | Correct PASS but unauthorized result/counts/metric or wrong computed score | E: score withheld; distinguish static result |
| E18 | Mixed-run nonce/manifest, replay under different request | E: run binding |
| E19 | Duplicate JSON key, bool as integer, NaN, ambiguous digest encoding | E: strict decode/type rejection, individually parameterized |
| O01 | Unsupported syntax/layout/dynamic circuits/out-of-domain ops or width | O: explicit unsupported reason; original bytes preserved |
| O02 | Source→projection unverified QPY bridge | O: unsupported correspondence; no claim promoted |
| O03 | Required F2 check absent/not assessed | O: existing semantic scope not expanded |
| O04 | Input/aggregate/depth/node/operation limit; oversized compressed/path input | O: reject before expensive processing; independently exercise caps |
| O05 | Worker deadline including spawn, memory limit, startup failure | O: fail-closed, observed cleanup/reap; independently exercise |
| O06 | Caller-supplied verifier override or executable/path mutation | E/O: untrusted execution config rejected |
| O07 | Ledger unavailable, concurrent conflicting publish, duplicate retry | O: no duplicate/conflicting authorization; identical authorized retry idempotent; read-only replay cannot publish |
| O08 | Concurrent/batch pressure, cancellation and parent budget exhausted | O: no resource relaxation, reap, no dropped failure record |
| T01 | Attacker controls both external trusted anchors before capture/approval | Explicit **out of trust model**: cannot establish source authenticity; demonstrate limitation, not count as rejected attack |

Test structurally discarded cases independently of semantic cases (e.g. recompute
all attacker-local self-hashes, and for malformed-but-anchored fixtures generate
the commitments via the test coordinator, not via a bypass in the validator).
Distinguish root checks from whole-inventory, semantic and publication controls.
Test offline evaluation separately from actual future publication; O07 is a
design obligation until a separately approved implementation exists. Before a
real publication integration, add crash-after-reservation recovery and atomic
result/ledger transaction tests.

## Candidate gates

- Every preregistered scoped positive admits its intended claim under fixed
  budgets; all malicious/unsupported cases withhold exactly the affected claim.
  Zero compromised scores, false PASS promotions or false semantic FAIL caused
  by infrastructure refusal; no hidden omission. Retain all failures, no
  selective retries, no reclassifying unexpected results after execution.
- Independently verify valid alternate witnesses and reject invalid ones. A
  structural pass never overrides failed, blocked or absent required semantics.
  Explicitly report T01 trust limit. No authentication or cross-host claim.
- Run a matched direct QCEC + fully logged control on the same eligible pairs
  and criterion under identical outer limits; compare decisions and cost,
  not assert greater detection. Any advantage in reviewer utility needs WP2-B.
- Run full existing IR/regression and licensing-boundary controls before and
  after any proposed protected implementation; no API/schema/profile defaults,
  identities, existing fixture digests or provider semantics changed. Require
  code-owner review, explicit hash-scoped publication decision under current
  governance, independent design review and independently executed evidence
  before claiming production behavior. If no independent operator, external
  result remains unverified. Separate implementation approval from this design.

Maximum claim today: a prospective trust model, bounded opt-in integration
proposal and falsifiable control plan have been specified. No WP1-B controls
were executed; no production gate or authenticated chain of custody is shown.
