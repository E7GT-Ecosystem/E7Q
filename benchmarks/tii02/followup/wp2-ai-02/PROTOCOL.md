# WP2-AI-02 — preregistration v1 (before data generation/collection)

Issue #107, draft PR #103; exact parent 28e720f2140a0084e2191209aff0284457f9fa8d.
Owner-authorised preparation only. Builder Codex. Status: PREREGISTERED,
NO EVALUATION RUN; no hidden corpus or key in repository. Prior synthetic AI
20/20 both arms, ceiling effect; no expected positive outcome. Objective:
exploratory test of presentation utility, not stronger detection, independent
human validation, execution confidence, commercial advantage or production
assurance. WP2-B #105 and WP5 #106 separate. No protected IR changes, no
hardware/provider jobs, no paid execution without separate approval.

## Arms and scope

Versioned packets_v2.py fixes public pilot only; full private cohort must use
the same lossless rendering contract. Common raw QPY source/emission bytes,
typed SHA-256 commitments, OpenQASM projection text and refs, mapping,
configuration/editions/criterion, counts/score observations, full ordinary
baseline/worker/direct and wrapped checker logs, resource outcomes and all
receipt facts. Ordinary arm receives full conventional field-path/value log;
structured arm receives original nested receipt with the same data, no
additional oracle facts or duplicate arm-specific information. Arrays and
empty objects preserved; assert reconstruction of every original receipt and
common data identical in both arms. For missing/partial receipt use identical
explicit absent/partial content in both; renderer fails on empty public
receipt, so private adapter must be separately reviewed and frozen before
trial, not silently repair absence. No rehash/normalization that changes the
attack. Identity labels distinguish QPY source and emitted bytes from QASM
prefix exports; projection correspondence remains a task, not verified by
labels. Strip shared would_admit and all final oracle/admission/expected keys;
raw checker verdicts are evidence, not ground truth. Scan free-text logs and
filenames for answers or case category leakage; keep historical source intact.
No real authentication asserted by self-hash. Present identical lossless
objects including tampered fields in both arms, with the same instructions
and tool availability. If an arm cannot represent a missing object or
contradiction, fix before trial, not after scoring. Visible structure means
non-blinded presentation; random opaque case/task IDs and hidden answers
mask labels, not format. No training on public known answers.

## Corpus and custody

30 previously unpublished full-length cases, 6 strata of 5 each fixed before
outcomes. Derive full realistic evidence from new bounded authorized local
QED-C/QCEC runs or faithful full-length clones of such observations with
explicitly annotated synthetic modifications (only in private answer key).
Keep actual run and mutated evidence distinct; no fabricated receipts as real
execution. No changing criteria/resource limits or using a protected gate.
Same source/projection/measurement rules and pinned benchmark versions as
TII tests, no paid hardware jobs. Case strata:
1. valid full preserved paths with admissible bounded score;
2. decisive semantic violations including deceptively good scores and map or
   coherent-phase distinctions;
3. wrong commitments/projection or cross-case and multi-object rebindings;
4. missing/truncated/unsupported evidence or resource refusals;
5. disagreement, ambiguous/undetermined checker evidence, near thresholds;
6. internally plausible but unjustified claims (e.g. score/result metadata
   inconsistent, unsupported execution/metric premise or configuration).
All categories require independently adjudicated reference semantic decision
and claim-admission target; clean cases not disguised as attacks. Cases can
exercise multiple defects, but the coordinator assigns one fixed primary
stratum. Do not select by arm performance. At least one challenging positive
case per eligible stratum (strata of exclusively unsafe cases exempt); balance
PASS/FAIL/UNDETERMINED and admit/withhold as feasible, disclose counts at end.
Require actual full original representations and logs, no shortened
substitute receipts; freeze case byte counts, token counts, provenance and
synthetic/actual distinction. No arbitrary minimum padding. If exact corpus
cannot meet the strata, stop and disclose; do not lower difficulty or
substitute cases after responses.

A separate consenting custodian/coordinator (not a reviewer session) freezes
exact case bundles, machine-checkable rubric/answers, requested claim and
criterion, supporting evidence pointers and expected roles/missing fields.
Reference by independent bounded oracle or verified controls where applicable;
malformed/unsupported cases may be UNDETERMINED, not forced FAIL. Custodian
holds private key/corpus and authorizes secure access to reviewer inputs ONLY;
do not send confidential evidence to a hosted model without explicit owner
and custodian approval. Do not use prior private AI data without permission.
Commit private manifest hash, exact artifact/runner versions and immutable
assignment seed out-of-band before task execution; do not publish low-entropy
answer-key hashes individually. No response/key release until lock. Each
case-pair equality check, leakage and context-cap review before freeze.
Independent custody is not asserted; appointment and private inputs pending.
If no custodian or adjudicated corpus, BLOCKED_UNVERIFIED. A held-out
maintainer-run simulation must be labeled non-independent.

## Reviewer allocation and budgets

Two explicitly named fixed model editions (same two editions both arms;
provider/model identifiers, date, system/task prompt hashes, temperature,
seed if available, max context/token settings, tool versions pinned before
first call, no auto-routing/model substitution). Each model reviews each case
in both arms using a fresh isolated session per task (60 per model; total
120 responses, 30 per arm/model). Custodian seed randomizes case order and
arm order, counterbalances each model 15 ordinary-first/15 structured-first;
second arm never shares prior context or outputs. No conversational memory,
other reviewer outputs, public result lookup, web or external retrieval.
Equal read-only controlled tools, if supported: strict JSON decode, UTF-8/
base64 SHA-256 and path lookup on current packet only, same tool budget <=10
calls, no execution of circuits/QCEC or access to hidden answers. If either
model cannot support equal tooling, stop before trials or preregister a
separate no-tools cohort (not substitute midway). Single response attempt,
no retry or post-hoc correction, <=180 s elapsed per task, <=1800 output
tokens; full packet + instructions <=96k input tokens and actual model
context limit, reduced only by rejecting pre-freeze unsuitable case, not
truncating. No model calls/charges authorized by this protocol; cost and
model settings require explicit separate approval. Record failed, refused,
missing, exceeded limits and tool errors. Latency measured from request to
final response including tool calls, input/output tokens as provider
reports including tool context where measurable, never impute unreported
cost/time. Two models/shared provider infrastructure are not independent
human operators or independent sampling units.

## Task and fixed scoring

Return: semantic decision PASS/FAIL/UNDETERMINED under named criterion;
ADMIT/WITHHOLD for exactly requested score; evidence pointers (paths/role
and digest) and reason; reconstruction answers for eight fixed fields:
(1) original source commitment, (2) original emitted commitment,
(3) source projection commitment, (4) emitted projection commitment,
(5) criterion and map status, (6) checker/edition/settings and scoped outcome,
(7) missing/altered/unsupported required premise or explicitly none,
(8) execution/resource and claim score scope. Fields with several elements
are scored 1 only when all required reference elements correct; no partial
credit, wrong namespace or invented missing evidence is zero. Exact
correct abstention (e.g. missing digest explicitly noted with path) earns
credit where key requires it. Freeze accepted formats and accompanying
evidence path synonyms before run; no response-dependent rubric edits.
Require answers from each isolated session in same machine-readable format.
Scoring by key and blinded adjudicator if feasible (record inability);
score machine-decodable values first, cite ambiguity and freeze before key
release. No inference that reviewer used a checker simply because answer
correct. Unsupported admission: ADMIT when reference WITHHOLD; missing/
invalid response counts incorrect decision, admission and reconstruction,
not fabricated ADMIT; report separately. All intended 120 responses are
denominator; paired slices per model/stratum; do not drop failed tasks.

## Endpoints and falsification gates

Primary endpoint: structured-minus-ordinary mean exact reconstruction
fraction across all 30 paired cases, averaging the two fixed models within
each case first (8 fields each). Report paired differences by case, model
and stratum, full denominators. No significance claim or assumed independent
model observations; descriptive exploratory decision rule predeclared.
Safety: zero unsupported admissions in structured arm, no missing/invalid
structured decision or admission result for positive utility claim. Require
structured decision and admission accuracy not lower than ordinary overall
or for either model; no model reversal on reconstruction (difference >=0
each). Directional positive utility only if safety + non-regression met and
primary difference >=10 percentage points. Secondary median paired task
time and token differences (only comparable complete pairs, report missing
counts), decision/admission accuracy and abstention; >=20% median time
reduction with no accuracy reduction is descriptive secondary signal ONLY;
cannot rescue failed primary or safety gate. No endpoint switching or
multiplicity-adjusted inferential claim. If all tasks completed and gates
pass but primary below threshold, no practically demonstrated advantage
(including another ceiling effect). If safety/non-regression fails,
negative for structured comparison, report failures; if not complete or
confounded, incomplete/inconclusive, not positive benefit. No prevalence
claim, human usefulness inference or commercial willingness-to-pay claim.

## Release of evidence and dependency holds

Return aggregate metrics, stratified results with small-cell restrictions,
model settings, limitations, negative outcomes and reproducibility manifest
after owner/custodian publication approval. Keep raw confidential cases,
answer key, responses, scoring scripts and verification records out of GitHub.
No actual new run or independent adjudication at preregistration. Before
execution freeze exact new case corpus, renderer incl null/partial cases,
scorer, rubric, tool interface, model/prompt/settings, budget, operator
disclosures and assignments in private immutable run record tied to this
protocol hash. Changes require new dated preregistration before responses.
WP2-B independent human trial, WP5 second-host run, WP1-B offline design
review, protected licensing and production integration do not inherit credit.
VQ-01 stays independent.
