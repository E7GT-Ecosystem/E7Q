# Owner-authorised review dispositions and follow-up gates

Reviewed snapshot: `9c5e245a7ed9b5c44b4e456faacf893a5fbc4331`; preregistered protocol `4ce27a1455a1160c3a9464d7cf5168a52944041b`.

Both audits were supplied by the owner. The prior publication asserted by the supplied text was not visible in the fetched PR issue-comment timeline; maintainer records were therefore posted separately. These are not a second independent review, a GitHub approval, or an external execution attestation.

## WP1 — CONDITIONAL_PASS (experimental fixture only)

[Audit record](https://github.com/E7GT-Ecosystem/E7Q/pull/103#issuecomment-8126432469).
Independent reviewer reported inspection and structural replay of the exact prior SHA-256 pin, code, cases and expected result flags. No full locked-environment matrix/QCEC/Qiskit/Aer re-execution, external distinct-host operation or production path test. 8 unchanged controls pass, 13 specified single-row malicious fixtures rejected, one intentional metadata rewrite passes semantic validation; no observed false acceptance/rejection among those specified controls. Structural provenance is not source authentication. Same-host deterministic witness equality is not a general witness validation contract. Earlier deadline failures remain negative operational evidence. No general robustness, production admission, superiority, commercial claim or external reproduction. Conditionally close **only** the fixture. External reproduction remains WP5.

[WP1-B #104](https://github.com/E7GT-Ecosystem/E7Q/issues/104) is DESIGN_OPEN: multi-row/full report substitution, compensating rehash, whole-arm omissions/truncation, unsupported/resource/concurrent conditions, independent witness validation and trusted commitment/custody design. Preregister controls and explicit threat model, verify compatibility/rejection conditions, obtain separate review of protected code/publication rights before changing production IR. No source authentication inferred from digest. No protected implementation changes in this checkpoint.

## WP2 — BLOCKED_UNVERIFIED (utility)

[Audit record](https://github.com/E7GT-Ecosystem/E7Q/pull/103#issuecomment-8126432747).
Independent methodological inspection confirms ordinary-evidence parity and adequate pilot packets, with visible receipt difference. No independent reviewer data, public cohort and answer leakage, insufficient actual randomisation/counterbalancing/blinding, no standardized reconstruction rubric, machine-checkable key, sample-size justification or statistical acceptance rules. Descriptive thresholds unmeasured. Pilot only. No incremental usefulness, superiority or commercial claim. A lack of data is not a negative result.

[WP2-B #105](https://github.com/E7GT-Ecosystem/E7Q/issues/105) is BLOCKED_UNVERIFIED: owner-nominated candidate @wingate-ag [invited](https://github.com/E7GT-Ecosystem/E7Q/issues/105#issuecomment-8126404978); acceptance, conflicts, independence and actual coordinator work not verified. Coordinator must independently generate/control unpublished cases and keys, freeze reference adjudication and statistical plan before responses, randomize/counterbalance assignments (each reviewer sees a case in only one arm, preferably two independent reviewers per arm per case), standardize reconstruction scoring, disclose format visibility and expectation bias, lock responses before key release. Predeclare primary endpoint, sample-size/power, noninferiority/safety, multiple outcomes, missingness and negative/inconclusive rules. No unsupported admissions accepted in C. Developers do not possess answer key or generate controlled confirmatory corpus; no confidential material published. No appointment or reviewer acceptance asserted.

## WP5 — BLOCKED_UNVERIFIED

[Independent second-host request #106](https://github.com/E7GT-Ecosystem/E7Q/issues/106); [separate operator nomination requested](https://github.com/E7GT-Ecosystem/E7Q/issues/106#issuecomment-8126405246). A distinct host and fresh pinned environment, actual run receipts and attributable operator independence remain outstanding. Historical artifact reproduced at historical exact head; corrected runner separately pinned and tested, see capture-order correction. Distinguish replay-only from fresh regeneration. Do not recover missing historical bytes by selective retry or overwrite developer evidence. No provider work.

All packages preserve existing semantics, criteria, evidence, identities, resource limits and protected licensing. No new native research, profile adoption or kernel repin. PR #103 stays draft/unmerged; VQ-01 #102 independent. Owner acceptance of bounded audit dispositions is not release, production readiness, market evidence, or formal certification.
