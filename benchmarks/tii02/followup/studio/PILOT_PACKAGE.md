# E7Q Assurance Studio — bounded commercial evaluation pilot (M2 proposal)

**Discussion draft, subject to owner and customer agreement. Not an offer,
contract, regulatory submission, warranty, or authorization to deploy.**
Positioning: Quantum Computational Assurance and Claim-Admission Platform.
Working pilot title: Computational Evidence Review. Scope is an expert-led
offline evaluation of evidence, not a production gate or hardware verifier.

## Customer problem and intended buyer

Quantum R&D teams, technical governance/assurance leaders, and public-sector
innovation programmes need to know whether a reported result is supported by
the declared circuit, transpilation criterion and retained evidence. E7Q
organizes reviewable evidence and documents limits, including explicit
withholding; it does not claim to improve QCEC detection. The first customer
is a design partner with a bounded evidence workflow, not someone requiring
certification, live QPU access or regulatory sign-off.

## Proposed fixed-scope engagement

**Pilot candidate:** 1 named workflow, up to 12 customer-authorized static
circuit-pair evidence packages, 1 agreed criterion (global-phase unitary plus
logical measurement correspondence), up to 4 qubits and 2048 operations per
member in the existing bounded domain. No dynamic circuits/reset, ambiguous
layout, unsupported calibration/timing, unverified QPY-projection bridge,
mixed provider semantics or live QPU. Inputs must be supplied evidence with
declared source/emission representations and exact editions/parameters.
If required evidence is absent or out of domain, report explicitly; no
substitution/reconstruction. This proposed ceiling is not measured delivery
capacity and requires acceptance of M3/M4 gates before customer work.
Resource ceilings remain unchanged: 5 s parent/5 s backend checker deadline,
2 GiB worker address space, one thread/16 simulations, nonparallel seed 0,
where the approved historical checker route applies. No customer data
accepted now; no automatic admission/publish or integration. Offline,
operator-supervised evaluation only if separately approved and verified.

Suggested duration **two working weeks after a scoped kickoff and required
gates**, not a promised date or SLA. No chargeable quantum jobs and no
automatic retries. If review needs new checking or more cases, quote and
authorize separately rather than expand limits. For Malta today: use only
three public historical rows in demo and discuss proposed pilot.

### Delivery workflow

| Stage | Provider and customer obligation | Deliverable |
|---|---|---|
| Discovery | Identify one high-value claim, owner, data classification and criterion; agree what is outside scope | Signed scope/evidence inventory proposal |
| Evidence intake | Authorized source and emitted bytes, maps, existing checker observations, tool editions, result/metric/shots if relevant; record absences | Case manifest and gap list |
| Offline evaluation | Approved bounded methods, explicit dispositions, no inference from sampled score alone; label historical vs fresh and missing refs | Review dossier for each case |
| Joint walkthrough | Inspect byte commitments and supporting/failing evidence; discuss ordinary vs structured format and observed effort | Evidence review meeting and handover |
| Closeout | Customer verifies inventory and limitations, records unresolved cases, chooses whether to pursue next-stage validation | Signed delivery acknowledgement, not semantic certification |

### Deliverables

1. One defined case inventory (including omissions and refusals).
2. Per-case evidence dossier: exact artifact hashes, representation
   correspondence claims/limitations, criterion, checker/edition/settings,
   recorded results and raw evidence pointers, outcome, scope and reason for
   supported/withheld/undetermined claims; no source authentication inferred.
3. Aggregate disposition table, issue list, cost/time observations with
   limitations and all negative results; no forced positive outcome.
4. Offline public-safe viewer walkthrough and handover instructions.
5. Joint review notes and next-step proposal only, not production admission.

### Acceptance and stop/exit

Accept delivery when all mutually agreed case IDs are accounted for (including
withheld/unsupported), all supplied artifact bytes have identified commitments,
every conclusion cites scoped evidence and limitations, no out-of-scope
case is falsely promoted to supported, and the agreed deliverable pack is
readable/handed over with missing data disclosed. Acceptance is completeness
of evaluation service, **not all cases PASS**, hardware fidelity, security or
certification. Unsupported admission is a critical failure and delivery
hold; stop upon evidence-custody breach, resource failure, unresolved
criterion or licensing issue. If data unavailable, offer a reduced, explicitly
agreed scope or terminate; no concealed substitutions. Proposed correction of
documented deliverable defects in agreed scope, no unlimited reruns; escalation,
payment adjustment, refund/termination and remedy must be negotiated in
written agreement before engagement. No implied acceptance by silence.

### Commercial terms worksheet (not binding)

- Proposed model: fixed-fee scoped evaluation with explicit milestones;
  separate fee for additional scope only by written approval.
- Candidate milestones: approved scope/kickoff, delivery of evidence dossier,
  joint walkthrough/acceptance. Actual amount, currency, taxes, payment terms,
  travel costs, invoice counterparty, cancellation and remediation terms TBD.
- No subscription, production license, redistribution, SLA, indemnity,
  accreditation or government endorsement implied.
- Pricing should reflect actual delivery labour and validated customer need;
  no measured willingness to pay or cost-justified advantage yet.
- Existing Apache/CC-BY-SA grants preserved; public Studio demo is not
  proprietary production IR. Any future source-available/commercial component,
  commercial terms/permission, authorship clearance and data processing
  arrangements require separate owner/rights review. Do not infer the legal
  ability to license protected components from this document.

### Data and operational boundary

Use public or expressly permitted de-identified evidence first. Before private
intake agree permitted purposes, classification, local storage location,
encryption/access custodians, retention/deletion, cross-border/provider data
restrictions, breach reporting and handover. No private inputs to demonstration
or third-party AI, no upload endpoint here. No customer commits to public
repository, no hidden telemetry. Evidence hashes identify bytes, not origin;
independent custody/authentication not established. No production service,
security testing, government compliance or legal advice offered.
Support for scoped pilot consists of agreed contact and review session;
response times, warranty, ongoing maintenance and retention are negotiated,
not asserted.

## Readiness gates before a paid pilot

- M1: demo rehearsal on actual laptop and browser; owner validates public
  messaging; current app is a read-only historical viewer, not a checker.
- M2: owner approves commercial scope/terms, validates buyer problem through
  interview and agrees whether pilot service is desirable.
- M3: complete/appropriately disclose WP2-AI-02 null/negative or pending
  results, independent WP5 reproduction status, actual delivery workflow
  tested against approved scope. No utility claim absent evidence.
- M4: owner/rights/security/customer data approval, evidence handling terms
  and commercial agreement before any payment or private intake.
- M5: separate protected implementation and production integration approval
  where required, WP1-B offline design review and independently verified
  scope; no implied merge/release. If production required, decline until
  gates cleared. VQ-01 independent.

The first saleable proposition is a **conditional, bounded evaluation
service** after scope, readiness and rights approval, not a sale-ready
production platform. No new claim of commercial validation.

Owner-only proposed pricing and negotiation worksheet prepared separately
for approval; no approved fee or offer published. The provisional meeting
window allows 4–8 weeks of further work (see MALTA_READINESS.md) but does
not waive M1–M5, independent evidence requirements or licensing approvals.
