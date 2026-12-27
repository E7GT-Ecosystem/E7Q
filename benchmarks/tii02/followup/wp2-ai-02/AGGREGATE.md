# Owner-supplied exploratory AI evaluation — aggregate disposition

Reported 2026-12-27; exact private run source/key not inspected by maintainer.
Two AI reviewers on shared infrastructure, 20 new synthetic cases across
five evidence categories, 40 responses. Simplified synthetic receipts; no
fresh QCEC. Reviewer reports independent byte-for-byte regeneration of
published E7Q reviewer packets (not independently reverified from private
records by this maintainer; not WP5 fresh computation/second-host execution).

| Metric | Ordinary evidence | Structured receipt |
|---|---:|---:|
| Correct decisions | 20/20 | 20/20 |
| Correct admission decisions | 20/20 | 20/20 |
| Evidence reconstruction | 100% | 100% |
| Unsupported admissions | 0 | 0 |

No measurable advantage. Ceiling effect; cannot infer superiority, equal
performance on realistic evidence, human utility or commercial differentiation.
Packet identity finding: receipt provenance refs identify exported OpenQASM
unitary-prefix representations, not original QPY bytes. Baseline A.would_admit
is true even when the recorded checker refutes equivalence. Both arms shared
it; this is a possible directional cue to admission, not demonstrated
arm-specific bias. Local inspection corroborates the two issues. Raw prior and
original packet generator remain immutable. The new public correction is
versioned separately, removes the cue, and preserves actual checker verdicts.

Private corpus, answer keys, responses, scoring scripts and verification
records were not provided for maintainer inspection and are not published or
copied here. No names or confidential case identifiers. WP2 pilot remains
exploratory, WP2-B human utility BLOCKED_UNVERIFIED, WP5 external reproduction
pending. Next WP2-AI-02 preregistered exploratory realistic packet trial #107.
No production publication/integration, no merge, VQ-01 independent.
