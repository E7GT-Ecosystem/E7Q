# E7Q institutional evidence intake | v0.1
**Status: PROPOSED / offline service design; 2026-12-28.** Quantum Computational Assurance and Claim-Admission Platform. No production integration, source authentication, hardware execution, payment, custody appointment or contractual commitment is authorised. Approval of this specification is not approval of WP1-B (#104), WP2-B (#105), WP5 (#106), WP2-AI-02 (#107) or VQ-01.

## 1. Engagement boundary and roles
Proposed first slice: up to 12 explicitly enumerated static, fully bound OpenQASM 2 source/emitted pairs (QPY originals when supplied, with exact edition), each at most 4 logical qubits and 2048 operations in **each** representation, including expanded custom operations under the agreed counting convention. No mid-circuit measurements, reset, classical control, nonunitary instructions other than terminal measurements, symbolic parameters, timing/calibrations, opaque operations or external includes beyond a pinned allowlist. Reject uncertainty rather than guessing. OpenQASM 3 admission remains fixture-only; provider/hardware execution is outside the offer. Static criterion: same logical wires, noiseless unitary up to a single global phase and unchanged terminal measurement relation; no inference from sampled distributions. A numerical score is a separate observation proposition.

Before any nonpublic transfer: owner approves scope, rights/licenses, confidentiality, data classification and security, authorised representatives and transfer/retention/deletion arrangements; agree deliverables, exclusions, conflict disclosure and terms separately. No secrets, credentials, personal data or classified content in packets; no public GitHub or browser upload of customer material. Use a separately approved offline access-controlled channel and workspace. Do not accept an archive before safe size/count limits, extraction restrictions and approval are documented. Requester owns claim and intended use; relying party approves claim/disclosure; submitter supplies evidence; capture custodian (if applicable) supplies independent commitment via separately authorised channel; analyst verifies bounded predicates; independent reviewer reviews, not self-approves. Roles and their authority/affiliation recorded; matching a digest does not authenticate origin.

## 2. Required submission inventory
One UTF-8 manifest and exact original bytes; never reserialize to manufacture a missing original. All path references relative, unique, no symlinks, duplicate IDs, traversal, nested archives or executable content; preserve raw bytes incl CRLF. Size, SHA-256, media type, role, case ID and producer/edition for each artifact; compare to the externally held expected inventory and commitments, if agreed, rather than package-supplied digest alone.

| Level | Required |
|---|---|
| Engagement | engagement ID, request/relying-party identifiers, authority/scope, capture date/time zone and source system, requested claims/use, disclosure limits, exact expected case IDs and required artifact roles/arms/checks, externally supplied request commitment and completion commitment where the policy requires them; recorded channel/custodian or explicitly absent. |
| Source and emitted | separate original bytes and SHA-256; format/edition; separate exported OpenQASM 2 bytes/commitments where used; projection tool/version/options and mapping from each original to each projection, no QASM-to-QPY identity assumption. |
| Transform | exact compiler/SDK/QED-C edition and source commit, basis gates, optimization level, layout/routing/coupling, seeds, initial/final layout, logical wire correspondence and terminal classical-bit map, parameters and transformation order, actual raw capture/logs and capture-before-score record. Explicit null for inapplicable values with reason; never equate absent with default. |
| Domain | qubit counts and operation counts for both originals and projections, counting convention, static/fully bound checks and independent bounded parser assessment with tool/version; correspondence and map validation. Claimed counts alone insufficient. Unproven membership -> WITHHELD. |
| Semantic checks | criterion ID/version, tolerances, global-phase handling, matrix-oracle and direct/wrapped QCEC versions, config and observed limits, raw verdicts/errors, completion/worker reaping, source/emitted projection refs, transcript and witness (input and both outputs, normalization/fidelity, independent circuit-to-vector correspondence when refuting); unsupported/timeout/disagreement not a refutation. |
| Observation, if score requested | simulator/provider context and edition, execution state/events, actual counts, shots, parameters, simulator RNG seed, measurement maps, target/noise model/basis, raw baseline console/log and runtime, metric formula/version and reference counts/distribution, score plus evidence binding and arithmetic replay. No provider status inferred from a local run. |
| Handover | case decision, rationale, exclusions, remaining uncertainty, reviewer/authority, inventory and manifest hashes, timestamps and redaction/deletion status. Separate historical decisions from new authority. |

Manifest shape (illustrative, not a production schema or self-authenticating token):
```json
{"schema":"e7q.offline-intake.proposed.v0.1","engagement_id":"example",
 "requested_claims":["static_equivalence","score"],"expected_case_ids":["case-01"],
 "commitments":{"request":null,"completion":null,"external_channel":null},
 "cases":[{"id":"case-01","artifacts":[
 {"role":"source_original","path":"case-01/source.qpy","format":"QPY",
  "edition":"explicit","size_bytes":null,"sha256":null}],
 "domain":{"source_qubits":null,"emitted_qubits":null,"source_ops":null,
 "emitted_ops":null,"counting_convention":null,"independent_check_ref":null},
 "transform_ref":null,"semantic_ref":null,"observation_ref":null}]}
```
Nulls here intentionally show an incomplete package; it cannot pass intake. Freeze the complete role matrix, field types, agreed byte limits, parser edition and counting rule BEFORE any actual intake; no defaults or optional arm omission. Customer data never included in public design fixtures.

## 3. Read-only preflight and independent axes
Proposed sequence: (1) scope/authority and safe envelope; (2) compare actual IDs/role counts to expected inventory exactly; (3) validate files and hashes against agreed external commitments; (4) validate structural refs, roles, editions, criterion/config and explicit gaps; (5) independently verify domain/mapping within bounds; (6) only under separate run authorization, isolated exact checker/oracle and observation verification; (7) human reliance decision and handover. No automatic retries, selective rerun or silent substitution. Existing resource ceilings: 5 s parent and backend, 2 GiB address-space cap, 1 thread, max 16 simulations, nonparallel seed 0. No quantum execution authorised by this document.

| Axis | Outputs (proposed offline labels; not new IR APIs) |
|---|---|
| Intake | READY_FOR_REVIEW / INCOMPLETE / INTEGRITY_MISMATCH / UNSUPPORTED / AUTHORITY_BLOCKED |
| Semantics | PRESERVED / REFUTED / UNDETERMINED / NOT_ASSESSED; no promotion from byte checks |
| Observation | VERIFIED / INCOMPLETE / INCONSISTENT / NOT_ASSESSED |
| Provider | independent vocabulary: DRY_RUN_ACCEPTED, PAUSED, OFFLINE, UNSUPPORTED_CAPABILITY, RESOURCE_REFUSED, SUBMITTED, EXECUTED, RESULT_RETRIEVED only with actual supporting event; otherwise unknown/not applicable |
| Claim | WITHHELD by default; eligible for relying-party decision only after every applicable premise, authority, independent check and policy passes. Historical ADMITTED signifies historical disposition only. |

Automatic rules (specification, not a deployed gate): missing role/field -> list exact paths and INCOMPLETE; duplicate/unexpected IDs/roles or byte/ref mismatch -> INTEGRITY_MISMATCH; domain unknown -> INCOMPLETE, verified outside bounds -> UNSUPPORTED; missing authority -> AUTHORITY_BLOCKED; non-PASS, conflict, unavailable oracle or missing/invalid observation -> WITHHELD for corresponding claim. Accumulate all applicable reason codes; never overwrite a refutation with a transport error or collapse BLOCKED into FAIL. Historical preserved claims cannot become newly authorised. Issue a gap list even for rejected intake; retain exact supplied bytes under authorised retention, request remediation in a new revision with new commitments; do not overwrite originals.

## 4. Acceptance and disposition
Delivery acceptance means 100% inventory accounted, all available checks explicitly reported, all unsupported or missing premises identified, digest manifest verifiable, no unsupported authorisations, and signed-off recipient acknowledgment only if actually obtained. It is not semantic success, institutional certification or buyer acceptance. Provide executive summary, case register, technical dossiers, source pins, evidence/gap matrix, review outcome, separate timings and manifest. Unresolved integrity or authority problem blocks reliance, not report preparation if lawful. Record negative findings even if all scores withheld. Before a paid pilot: separately approve terms, real rights/security workflow, capacity and human rehearsal, exact manifest schema and control review, customer agreement; production integration remains blocked. Never call self-hashes source authentication or static equivalence hardware truth.

## 5. Historical rehearsal mapping (observed, not a prospective intake validation)
12 selected public rows at 9c5e245a7ed9b5c44b4e456faacf893a5fbc4331, path benchmarks/tii02/evidence/followup.json.gz, compressed SHA-256 144a1e50f48290816045cc8104543903ac70d3c873fd9f217465b852a22b3ce1. 9 historical admissions, 2 refuted withheld, 1 blocked withheld. 44/44 available byte checks and 235/235 available consistency checks, 11/11 receipt role matches. 9 repeat rows lack counts, shots, simulator seed, parameters, baseline console/time. Blocked row also lacks original/projection bytes, mapping and raw checker data; 11 assessed pairs' 2048 ceiling not independently recomputed. Thus 12/12 cannot be newly authorised under this specification (authority absent; domain unproven or blocked; 10/12 observation gaps). No new semantic checks or source authentication. Rehearsal archive reverified 18/18 manifest entries and 12/12 dossiers on same host. Source: #108 closeout comment 8144310859.

Kernel alignment: Operating Kernel v0.2 sections 9–11 support explicit bounded claims, source/view distinctions, independent axes and negative records. This is a proposed service contract, not implementation of native EEC-Q/SF/CFS or a claim that E7G-T has been proved. Existing IR and APIs untouched.
