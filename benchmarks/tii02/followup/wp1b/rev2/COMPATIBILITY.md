# D6 — compatibility review plan

Read-only mapping at exact parent 77a435942e6256d9d2b46edb573e8617796ad63d.
Kernel alignment and build plan retain native quantum semantics, criterion,
identities, representation/source distinctions, existing default IR/F0/F1/F2
and provider vocabulary. No new native work or kernel repin.

| Interface / consumer | Disposition | Future compatibility/rejection test |
|---|---|---|
| conformance.validate_graph | retain | Known F0/F1 valid/invalid artifacts and IDs unchanged; structurally self-rehashed graph must not bootstrap external inventory |
| semantic.DEFAULT_REGISTRY / validate_semantics | retain | Existing native profile checks unchanged; no implicit QCEC registration/default PASS; scoped required missing check remains withheld |
| qcec_workflow and native_qcec_workflow | retain | Existing APIs, readmission, source recovery, map and criterion semantics unchanged; verify no auto-publication from claim text |
| qcec.evaluate / map_verdict | retain | Exact settings, unsupported/probabilistic/deadline/refusal outcomes, process and memory limits unchanged; no caller override trusted |
| canonical.identified_digest | retain | Existing canonical identities intact; new external raw SHA-256 never replaces them |
| receipt_binding / compiler and legacy workflow | retain | Existing Q-A4 and bounded replay contracts unchanged, no source authentication inference |
| Provider outcomes and public imports | retain | Independent axes, old imports/editions/behavior untouched; no submission or hardware use |
| Proposed separate offline policy | adapt only after approval | Opt-in only, explicit scoped output, no mutation or publication; no default path changes |

Review `PINS.json` source blob pins; compare actual parent vs candidate
source/schemas and behavior in a later approved implementation PR. Baseline
and after-change full IR/regression/licensing tests and API/import golden
vectors; include existing TII evidence/replay digests, unsupported imports,
negative timing/resource tests and checker controls. A documentation-only
diff is evidence of no code change in this checkpoint, not proof that future
adapter integration is compatible. Protected open-core publication requires
explicit hash-bound retain_public_terms decision or separately cleared route;
no authorization inferred here. See docs/licensing/COMMERCIAL_POLICY.md.
