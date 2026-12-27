# Owner-supplied adversarial review — revision 1 disposition

Reviewed exact head 77a435942e6256d9d2b46edb573e8617796ad63d,
parent 96822b5976bdce77a2751e344f8d393cd9606b5d. Owner supplied the
review; reviewer independence and actual external execution are not
attested by this maintainer record. Verdict: **BLOCK production path;
DESIGN_OPEN only.** No implementation/tests/frozen fixtures existed at
the reviewed head. The reviewer recognised the pessimistic threat model,
two external anchors, separate axes, fail-closed policy, T01 limitation,
resource isolation and opt-in boundary.

| Finding (review severity) | Disposition in revision 2 |
|---|---|
| 1 Critical: assumed relying-party and custodian trust, overbroad hardening terminology | Accept; rename #104; explicit compromise matrix and conditional result |
| 2 Critical: no concrete custodian interface | Accept; offline local handoff with independently provisioned input channels, run binding, no identity authentication |
| 3 Critical: underspecified expected completeness | Accept; closed policy role catalogue, machine-readable request/completion schema, role cross-checks and fixed test examples |
| 4 High: witness thresholds/rules unspecified | Accept; fixed complex order, normalization, phase, operator/fidelity rules and guard band |
| 5 High: scope creep in score settings | Accept; exact fixture-only Hellinger definition and pinned observation; no arbitrary score imports |
| 6 High: ledger absent | Accept; publication explicitly out of scope, no ledger or reusable authorization issued |
| 7 Medium: compatibility unproven | Accept; read-only compatibility plan and future regression gate, no assertion |
| 8 Medium: controls unexecuted | Accept; freeze review inputs and analytic keys, independent execution still open, no WP1 credit inherited |
| 9 Medium: T01 marketing risk | Accept; mandatory limitation in result text |
| 10 Low: owner-driven review | Accept; request independent challenge, no appointment inferred |
| 11 Low: platform framing exceeds slice | Accept; narrow profile-only hypothesis; no product evidence |

Qualification: a compromised custodian can undermine its corresponding
binding or custody inference without logically invalidating a separately
recomputed bounded unitary result. Do not combine these axes into a trust
score. No protected implementation until independent design review,
frozen accepted fixtures/rules, separately approved publication/licensing
scope and explicit decision on offline-only work. No production path,
commercial or hardware claim. Existing WP1 result remains conditional
fixture-only; WP2-B, WP5 and VQ-01 unaffected.
