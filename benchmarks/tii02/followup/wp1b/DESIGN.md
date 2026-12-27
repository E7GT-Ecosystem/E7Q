# WP1-B — trust-rooted claim-admission design (review candidate)

Status: **DESIGN_OPEN; no implementation or experimental result.** Issue #104,
PR #103. Inspected parent `96822b5976bdce77a2751e344f8d393cd9606b5d`.
WP1's 22/22 fixture remains conditional; the WP1-B obligation is not satisfied
by that result. This is a proposed opt-in policy for the Quantum Computational
Assurance and Claim-Admission Platform, not a change to E7Q-IR semantics.
Existing kernel alignment, APIs, identities, public terms and evidence remain
unchanged. Obtain independent design review and explicit licensing/publication
clearance before protected implementation. VQ-01 and the WP2-B trial are
independent. WP5 external reproduction remains open.

## 1. Scope and existing boundary

First candidate: static, bounded external OpenQASM 2 pairs admitted by the
existing reader/QCEC path, at most four logical qubits and 2048 operations per
circuit; full unitary prefix + terminal logical measurement correspondence,
up to global phase, tolerance 1e-8 for matrix comparison. Reject/withhold
unsupported syntax, dynamic control, unbound parameters, non-terminal
measurement, reset, ambiguous wire correspondence/layout, and any representation
not admitted by the existing path. No new gate support or transpiler policy.
QPY capture may be retained as upstream evidence but is not interchangeable
with QASM projections: no QPY-to-QASM semantic claim without separately
checked correspondence. The first slice is synthetic/local-only; it is not an
automatic migration of the TII benchmark or an OpenQASM 3 admission path.
No physical execution or provider validation claim. No new provider outcomes.

Read-only inspection at the parent identifies these integration boundaries:

| Existing route | What it provides | What it does not establish |
|---|---|---|
| `src/e7q/ir/conformance.py` F0/F1 | Shape, identity, present refs, negotiation, claim contract | Externally expected complete evidence inventory or trusted custody |
| `semantic.py` F2 | Registered, scoped semantic checks; unsupported/pending checks remain distinct | Default QCEC validation of arbitrary graph claims; required checks cannot be inferred merely from F2 invocation |
| `qcec_workflow.py`, `native_qcec_workflow.py` | Captured source/projection, scoped checker assessment, typed mapping/admission constraints | Whole-package external trust or arbitrary benchmark receipt substitution |
| `qcec.py` | Spawned bounded evaluation, mapped verdict, instrumentation | Authentication of replayed worker metadata; arbitrary caller backend override is not trusted |
| `canonical.py` | Canonical JSON and self-identity digest | Source authentication; raw bytes equality; general cross-language canonicalization |
| `receipt_binding.py` | Q-A4 opt-in offline supplied binding constraints | Hardware execution, F3 authentication, or generic complete graph validation |
| `compiler_workflow.py`, `legacy_receipt_workflow.py` | Workflow-specific replay validation | Universal policy for unrelated graphs |

Review existing SECURITY_AND_TRUST and RECEIPT_BINDING contracts before
implementation; do not broaden them. A structurally valid graph, a claim
statement, a self-ID, a stored PASS, or an F2 report alone is never this
policy's score-admission authorization. Check exact required semantic results
and their domain. Preserve original graph/report and its status.

## 2. Threat model and trust boundaries

Untrusted inputs: report transport, raw circuit bytes, graph, receipts, scores,
evidence index, candidate metadata and claimed resources. Adversary may remove
entire arms/rows, truncate, mix runs, replace all bytes, swap source/emitted
roles, compensate with new self-hashes and IDs, rewrite metadata, forge
worker/config fields, replay old runs, supply pathological inputs or race
publication. A legitimate resource refusal is not an equivalence refutation.

Trusted for this candidate only: relying-party policy and independently
established expected request commitment; a completion commitment retained
outside the package by a designated capture custodian; local pinned checker
and parser executables and trusted orchestration/measurement of resource
limits; externally maintained run-nonce/publication state where publication
is requested. No trust in arbitrary backend callbacks. Distinct checker
methods corroborate only their shared bounded domain, not the software supply
chain. Custodian authorization/identity, secure delivery, host integrity,
correctness of the expected request, and pre-anchor compromise are assumptions,
not established by hashes. A full substituted package and substituted trusted
anchors are indistinguishable by this design. No F3/signature/key management,
clock attestation, device truth or general source authentication claimed.

## 3. Two commitments; independent outcomes

Proposed **request commitment** is issued/retained by the relying party before
generation and outside the supplied report. It binds profile/criterion,
policy and source/config/version digests, expected ordered case IDs and
required roles/arms/checks, maximum budgets and a unique issued nonce.
It cannot bind unknown post-run results. An expected role must appear exactly
once per declared case; an unavailable role must be explicit, with reason and
no invented success evidence. Reject duplicates, undeclared roles and omitted
whole rows/arms. Explicit non-PASS placeholders establish completeness of
record, not sufficient evidence for admission.

Proposed **completion commitment** is retained out-of-band by the designated
custodian at capture completion. It binds request digest, nonce, ordered
inventory and actual byte digests/lengths/media types for each raw object
(including graph, receipt, source, emitted, projection and any result), and
explicit failure records. The verifier gets the expected commitments from
the trusted context, NOT from the untrusted package. A manifest and digest
delivered together with that package cannot bootstrap trust. The two
commitments bind completeness and bytes relative to the entrusted anchors;
they do not independently authenticate origin. Raw bytes hash and canonical
IR self-ID are separate fields with separate checks; reject duplicate JSON
keys before canonicalization, non-finite numbers, ambiguous encodings and
bool-as-int type confusion. Existing canonical algorithm is unchanged.

Proposed decision axes (design names only):
- **anchor/binding**: absent, mismatch, matched relative to supplied trusted
  expectations; separate provenance-origin status remains unverified.
- **semantic**: existing scoped assessment statuses (including BLOCKED,
  UNSUPPORTED, NOT_ASSESSED), never inferred from an anchor or distribution.
- **provider**: existing independent provider outcome vocabulary, unchanged;
  static validation asserts no submission, execution or retrieval.
- **claim admission**: ADMITTED or WITHHELD for the exact stated claim, with
  machine-readable reasons and references. No new enum or public API yet.
  ADMITTED is neither provider acceptance nor commercial certification.

## 4. Prospective decision procedure

1. Obtain trusted policy/anchors; enforce input bounds before decoding;
   snapshot raw bytes once (no mutable paths or network retrieval). Verify
   expected request and completion commitments, inventory cardinality, exact
   byte digests and run binding. Missing independent anchors: WITHHELD, not a
   semantic FAIL. Keep original rejected evidence within retention bounds.
2. Run existing F0/F1 on supplied graph, checking contract/negotiation and
   unique roles; compare raw-source/representation/projection and graph refs
   against externally expected role bindings. Do not equate F1 with complete
   inventory. No silent defaults or policy derived from attacker fields.
3. Independently parse the admitted pair, derive and check logical
   measurement map and unitary prefix. Require fresh direct QCEC and bounded
   matrix oracle on the same pair under pinned settings; observed config and
   limits come from trusted orchestration, not receipt assertions. For this
   candidate use MQT QCEC 3.9.0, Qiskit 2.5.0, 16 simulations, seed 0,
   one thread, nonparallel, numerical tolerance 2.2737367544323206e-13,
   fidelity threshold 1e-8, existing mapped verdict. Exact dependency/source
   hashes to be frozen before implementation experiment (no substitution).
   Both methods must support the criterion; exact and phase-equivalence are
   not interchangeable under an exact criterion. On inconclusive/disagreement,
   retain both observations, WITHHELD; do not label a semantic violation solely
   because of operational failure. Recompute any required F2 checks through
   the existing registry, fail closed for absent/unsupported required checks.
4. For a claimed refutation, a supplied witness is an independently verifiable
   certificate for this domain: validate finite normalized complex input vector
   on declared logical wire order (dimension 2^n); recompute output vectors and
   phase-invariant fidelity, compare declared values under a pre-pinned numerical
   rule; require a decisive difference, not equality to the author-selected
   witness. For a measurement-map refutation use explicit discrete mismatched
   assignment and verify both maps. Missing/invalid witness fails evidence
   sufficiency; it does not prove equivalence. A PASS requires the full bounded
   operator and map check, not a finite list of sampled probabilities.
5. Admission is claim-specific. Static equivalence may be supported only by
   concordant relevant PASS plus all required bindings, checks and resources.
   A score claim additionally needs a trusted-context result commitment,
   declared metric/version/settings/shots/expected distribution and measurement
   correspondence, exact admissible counts/result and independent recomputation
   of the numerical value. First slice permits only pinned local-simulator
   observation fixtures; static PASS is not proof of actual execution, and a
   score observation does not supply semantic PASS. Any missing score premise
   withholds the score while retaining bounded raw observations. No compromised,
   unsupported or unassessed score published. A refutation can have its own
   bounded evidence record; it cannot admit the refuted score.
6. Publication (a later separately authorised integration) uses an atomic
   compare-and-set on the independent issued-nonce ledger binding exact
   claim/request/completion/policy; concurrent duplicate publishes cannot
   authorize multiple conflicting outputs. Identical retry is idempotent and
   audit replay is read-only. Missing/contended/unavailable ledger fails closed
   for publication. Offline design/fixture evaluation is not publication.
   Source-preserving reject paths record reason, stage and available commitments
   without fabricating a witness, outcome or provider event.

## 5. Resource and compatibility obligations

Prospective limits for the first slice: uncompressed package <=16 MiB,
<=64 artifact objects, <=128 relations, <=1 MiB per carrier, strict bounded
JSON depth (32) and node count (100,000), <=4 qubits, <=2048 ops/circuit.
These are proposed candidate limits informed by Q-A4, not changes to it.
Reject before costly allocation where possible; no arbitrary archive extraction,
path traversal, user callback or executable selection. One serial worker at
a time, 5 s parent deadline including spawn per checker, 5 s backend timeout,
2 GiB soft/hard RLIMIT_AS before native import, same thread/seed/config pins as
WP3, reaping even on refusal. Bound whole local decision to 30 s; stop rather
than extend on partial progress. Bound matrix allocations by dimension, use
fresh workers and shared aggregate budgets for batch/concurrent tests; parent
input caps are not a measured universal RSS bound. No selective retries.
Independent controller observes worker lifecycle, exit and timeout; absence of
observed enforcement withholds. Atomic capture before publication; retained
failures cannot be overwritten by successful retries.

No changing protected IR, defaults, source hashes, F-level meaning, licenses,
kernel pin or public identity algorithms. Opt-in adapter/policy must coexist
with old paths. Freeze exact policy, controls, dependencies, expected outcomes,
limits and scoring rule before running; preserve failures, compare competent
matched direct QCEC + full logs, and seek independent review. This design does
not assert higher detection, measured auditor usefulness, source
authentication, operational readiness, or commercial differentiation.
