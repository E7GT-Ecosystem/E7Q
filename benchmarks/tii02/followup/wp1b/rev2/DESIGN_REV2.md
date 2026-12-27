# D1–D6 — conditional offline evidence and claim assessment (review candidate)

**DESIGN_OPEN. Production integration and publication BLOCKED.** Supersedes
only prospective WP1-B design choices in ../DESIGN.md and ../CONTROLS.md;
retains prior records and all existing boundaries. Exact inspected parent
77a435942e6256d9d2b46edb573e8617796ad63d. Builder: Codex, owner-authorised
design/fixture preparation, branch milestone/e7q-tii-02. No protected code,
schema registration, provider activity, or actual gate execution.
No independent execution or appointment asserted.

## D1 — trust contract and handoff

Offline evaluator receives three distinct channels (a conceptual interface,
not a new public API): (i) relying-party request bytes and independently
provisioned expected SHA-256, (ii) custodian completion bytes and independently
provisioned expected SHA-256, (iii) untrusted transport of object bytes.
The evaluator operator manually obtains the two expected commitments directly
from the designated parties via an independently controlled channel (e.g.
separately provisioned read-only media). The operator records the asserted
party labels, channel and receipt date as **unverified operator declarations**;
these are not signatures or authenticated timestamps. No use of network, package
paths, package-provided expected roots or self-asserted custodian identity.
Bind both commitments to a single relying-party-issued 128-bit nonce (32
lowercase hex digits), exact policy and request digest. Custodian is designated
in request; completion repeats label and nonce; labels are identifiers only.
If the operator cannot establish trusted-context provision of either root,
withhold. No automated source authentication channel is designed or claimed.
Independent host/attestation, identity verification and key management remain
outside the slice. The controlled fixture context simulates separately retained
roots; it is not evidence that any custodian or delivery channel is trustworthy.

| Compromise/event | Consequence |
|---|---|
| Untrusted package alone replaced/omitted/rehashed | Mismatch against independently provided expected roots or required inventory; withhold |
| Request issued incorrectly or relying party compromised | Intent/required inventory assurance depends on that premise; no claim that intended computation is correct |
| Custodian compromised before anchoring | Source/capture/result origin not established; a separately recomputed circuit-pair semantic result is still scoped to supplied bytes, not original intent |
| Both roots substituted/colluding parties | T01: indistinguishable as binding; no claim of authentication, no credit as rejected attack |
| Transport changes after anchor | Byte mismatch, not a semantic refutation |
| Trusted checker/host compromised | All affected computed results unverified; no software supply-chain certification |
| Old valid nonce/request replayed | Offline assessment only; no uniqueness, freshness or publication authorization |

Mandatory text on every future result, including a positive result:
**Conditional offline assessment of supplied bytes under designated trust
assumptions; does not authenticate source or custody, establish hardware
truth, certify security or authorize publication.** A positive binding is
not an authentication decision.

## D2 — commitment contract and closed inventory

Contract files: commitments.schema.json, policy.json and example.json. They
are local design fixtures, not E7Q-IR schemas or existing canonical IDs.
Strict JSON UTF-8 bytes (no BOM, duplicates, nonfinite values, invalid UTF-8;
no implicit normalization); hash received raw bytes with SHA-256. Schema
validation plus explicit cross-record predicates below is required; JSON
Schema alone cannot enforce the full contract. For reproducible example bytes
use JSON compact sorted keys, ensure_ascii=true, no trailing newline; this
does not replace E7Q canonicalization. Length/hash bind raw object bytes,
not a parsed or reserialized value. Lowercase hex SHA-256, strict integer
types, case IDs and role enums, no arbitrary path/URL fields.

Policy is externally selected by exact digest, never package-negotiated.
Each case has exact ordered roles determined by policy and claim kind, not
chosen by the requester. Request lists ordered distinct case identifiers,
claim kind, expected source and emitted byte refs and exact role lists;
for a prospective transpilation with unknown emission this slice must wait
until the emitted bytes are captured and a new pair request is issued.
Pre-run here means **before offline verification**, not pre-transpilation or
pre-execution. It cannot establish that the emitted circuit was submitted.
Completion lists every role in exactly the requested case/role order, one
entry per role. Present entries carry SHA-256, byte length, media; missing
entries carry enumerated reason, no fabricated bytes or successful assessment.
All roles in the first slice are mandatory for their claim. An explicit missing
entry makes the record complete in inventory terms but withholds the claim.
Optional role P05 from rev1 is deferred; no optional role loophole.
Source and emitted hashes/length/media match request and actual objects.
No extras, duplicates, cross-case rebinding, implicit defaults, substitute
checker versions, unlisted roles or role-selected URI. Source/emitted swap is
rejected unless the two bytes are exactly identical (no distinguishable
semantic change). Distinct cases may lawfully share raw bytes but roles
remain separately bound. Graph, projection and assessment refs must agree
with existing imported representation and fresh check results. No result or
raw worker data can replace evidence of actual controlled fresh recomputation.
Expected roles are machine-checkable even when a hostile completion is
independently anchored; anchoring cannot waive a policy role.

Package roles and limits are fixed in policy.json. Max 4 cases, each <=4
qubits, <=2048 ops inclusive of terminal measurements, 64 objects/128 graph
relations, 1 MiB per object, 16 MiB total raw input (includes both anchors,
transport and policy; no archives), max JSON depth 32/nodes 100000. Input
bounds before decode/allocation; no callbacks/path traversal. Role media types
fixed by policy. Host-side enforcement needed; not asserted by fixture bytes.
Initial design deliberately restricts syntax to single q/c register, complete
unique terminal measurement permutation, explicit qelib1 include and h,x,z,cx,id
(and only if admitted by existing reader), no reset/dynamics, no layout,
custom gates or arbitrary include. Projection must be independently derived
from admitted unitary prefix; preserve exact captured source/emitted bytes.
Unsupported reader/projection -> WITHHELD. A separate static prefix checker
must not silently pretend measured circuits are unitaries.

## D3 — fixed numerical and observation contract

Criterion e7q.ir.qcec-numerical-global-phase v1 plus exact terminal map, not
exact phase-sensitive equivalence. Adopt QCEC 3.9.0, numerical tolerance
2.2737367544323206e-13, fidelity threshold 1e-8, seed 0, 16 simulations,
one thread, nonparallel; pinned Qiskit 2.5.0, other editions in PINS.json.
Logical basis |q[n-1]...q[0]> index sum 2^i q[i], classical map ordered by
qubit index. Use binary64 complex values, finite components. Unitary check
max absolute entry of U*U-I and V*V-I <= 1e-8 (star = conjugate transpose).
Phase alignment p = trace(U^* V)/abs(trace(U^* V)) when magnitude >1e-12;
compare max abs(V-pU). If magnitude <=1e-12, no phase alignment claimed;
refutation requires independently checked witness. PASS only if phase
comparison <=1e-8 and maps identical and mapped QCEC PASS. Inconclusive
for residual >1e-8 but <1e-6; FAIL only with decisive witness (or exact
map mismatch separately). QCEC disagreement or unresolved criterion -> hold;
a unitary PASS with a map FAIL is not checker disagreement if QCEC on prefixes
agrees and the discrete map was independently verified.

Witness: explicit complex pairs [real,imag] dimension 2^n, finite,
norm-squared within 1e-10 of 1, normalize once after validation. Recompute
Uψ,Vψ, require both outputs normalized within 1e-8. Recompute squared
overlap F=|<Uψ,Vψ>|^2; reject outside [-1e-10,1+1e-10], clamp only roundoff
within that interval. Claimed fidelity within absolute 1e-9; decisive
1-F >= 1e-6 (guard band). Claimed output vectors, if supplied, match
recomputed vectors with max absolute error <=1e-9 in declared convention,
no fitting. Nonfinite, wrong order/dimension or no decisive evidence ->
WITHHELD, not PASS; do not require equality to author-selected witness.
Map witness exact differing (qubit, classical index) in recomputed complete
maps, with both assignments cited. Witness is not substitute for full
operator PASS. Analytic reference keys are maintainer-specified hypotheses,
not independently executed evidence. An exact boundary fixture may remain
NOT_ASSESSED; no tuning after seeing outcomes.

Score kind restricted to one exact synthetic observation fixture H-256,
256 shots, seed 17 (declared fixture metadata, **not an execution assertion**),
distribution {0:0.5,1:0.5}, exact counts {0:128,1:128}, one qubit, H/H
pair and identity measurement map. Hellinger fidelity defined as squared
Bhattacharyya coefficient (sum sqrt(p_i q_i))^2, probabilities from counts
divided by 256, strict nonnegative integer counts and no missing/extra keys.
Require score 1 within 1e-10 after recomputation, correct independently
anchored observation bytes and all static premises. This is a numerical
fixture check only, no simulator run or actual observation inferred; no
other seed, simulator, shots, distribution or score supported. Broader
observations require a new reviewed policy.

## D4 — offline-only disposition

No production publication, ledger, atomic compare-and-set, nonce consumption,
authority token or downstream automatic score publishing. Return scoped
withhold or conditional offline assessment only; even positive result is
marked publication_authorized=false. No endpoint, CLI or API yet. Audit
replays are repeatable read-only assessments, not proof of freshness.
O07 remains deferred as a production requirement, not a passed control.
Future ledger design, crash recovery, concurrency and multi-host consistency
need separate authority. Resource controls still apply to offline checks:
one serial worker, 5 s parent deadline including spawn, 5 s backend timeout,
2 GiB soft/hard RLIMIT_AS before native import, 30 s whole assessment including
cleanup; stop rather than relax or retry. Stated operating system scope
Linux; parent input bounds not universal RSS. Actual enforcement and child
reap must be observed in future run, not inferred from stored metadata.

## D5 — frozen fixture review inputs, not results

POLICY, exact editions/source pins, schema, example and analytic circuit/score
keys in this directory are byte-committed by SHA256SUMS. Reference corpus
is public and maintainer-prepared; no independent key custody or execution.
examples are binding-layer vectors with intentionally missing required
checker/IR roles; none is a complete positive admission packet. Semantic
reference fixtures contain exact source/emitted bytes and independent-method
analytic derivations to be checked by reviewer; later generated complete
graphs, projections, fresh receipts/limits and independently adjudicated keys
must be frozen separately before any implementation experiment. Mutation
recipes for all remaining rev1 controls are prospective, not frozen
executed cases. No WP2-B corpus reused. Lock exact package versions by
existing TII lock byte digest, source blobs and CPython version; wheel
hashes and reproducible clean-host availability not established. No
dependency substitution if unavailable. No claim of independent reviews/tests.

## D6 — IR compatibility gate

Read-only retention of existing kernel pin fc4cdf95c6434e653efbe017587aab60b4b2a86c,
profiles opt-in; no migration or changes to IR IDs/types/criteria. See
COMPATIBILITY.md. Design namespace only, no changes to protected IR, schemas,
default registry, public API, provider outcomes, source representation,
licensing register or existing evidence. Require independent design review,
implementation-specific approval, hash-bound licensing/publication decision
and independent verified fixture results before any claim of production
behaviour. No production integration even if offline design accepted.
VQ-01 independent. WP2-B reviewer utility and WP5 external reproduction open.
