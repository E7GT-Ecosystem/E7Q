# WP5 — second-host preflight and receipt kit (preparation only)

Issue #106, draft PR #103. Parent 2440e9c1694e4233e4a99e32819f014476b027f2.
This adds operator convenience only, not a quantum checker, gate, execution
or independent attestation. Retain REVIEWER_AND_OPERATOR.md and
OPERATOR_ADDENDUM.md. Historical execution: exact
9c5e245a7ed9b5c44b4e456faacf893a5fbc4331. Prospective corrected execution:
exact 96822b5976bdce77a2751e344f8d393cd9606b5d, with separate outputs; never
substitute for historical results. Neither is the latest PR head.

## Operator steps

1. Explicitly accept role and disclose affiliation/prior exposure/contributions,
   whether machine and environment are independent/distinct, and how the
   relying party can confirm attribution separately. No WP2-B hidden cases or
   keys. An operator can report a blocker instead of executing. No use of paid
   or hardware providers. Do not copy developer host or virtualenv.
2. Obtain this kit at its published exact commit outside both source checkouts,
   verify SHA256SUMS against an independently retained commit/reference.
   Independently fetch/checkout the historical or corrected E7Q revision and
   QED-C revision in PINS.json; verify Git origins and full commit. Prepare a
   fresh venv **outside both checkouts** using CPython 3.12.16 on Linux. Record
   package repositories, wheel hashes if available, installation commands and
   logs. Install existing version lock, then editable QED-C and selected E7Q
   source with --no-deps, as in historical instructions. Version lock is not
   an offline wheel lock. If exact versions or artifacts unavailable, return
   blocker; do not silently substitute. The tool deliberately requires exact
   Python for its preparation-ready label; other editions must be reported
   separately as deviations, not exact pinned execution.
3. Launch with the actual fresh Python. Example (replace paths deliberately):

       export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
       export PYTHONPATH="/absolute/historical-e7q/src"
       /absolute/fresh-venv/bin/python -B /absolute/kit/preflight.py --mode historical \
         --e7q /absolute/historical-e7q --qedc /absolute/qedc \
         --output /absolute/new-historical-output

   The output directory must be new and outside both trees. Preflight checks
   exact clean Git roots and file blobs, lock bytes/versions, prior compressed
   and decompressed digests, Python, POSIX limit availability, GNU timeout,
   effective module origins, thread environment, pip freeze/check. It never
   imports quantum packages or runs experiments. PREPARATION_READY is only
   readiness for an operator to consider execution; BLOCKED_PREFLIGHT (exit 2)
   retains failed checks and dependency receipts. It is not a host attestation,
   proof of resource enforcement, wheel-byte verification or admission.
4. If ready, review command-plan.json, execute each historical command exactly
   once in specified cwd with unchanged environment, 90/240 s caps and 5 s
   kill grace. Preserve each stdout, stderr, actual argv, UTC start/end,
   exit status (including timeout/failure), output filenames and digests.
   A stopped/skipped command needs explicit reason. Do not replace missing data,
   repeat a favourable subset, change limits or retry selectively. Record any
   observable actual worker limit/reaping facts; a timeout command is not by
   itself a proof of cleanup. Mark stored receipt replay separately from fresh
   generation. If a failure compromises subsequent prerequisites stop and
   record the remaining steps as not run.
5. For corrected mode use a separate exact checkout, fresh venv/out path and
   matching PYTHONPATH. Capture regression is distinct from the **entire**
   32-observation follow-up rerun (only with operator authorization and feasible
   resources). Neither recovers the missing historic artifacts. Two width-5
   cases remain outside bounded scoring; report actual capture and blocked
   outcomes; do not select only these cases. No implementation or production
   integration is authorized.
6. Fill OPERATOR_RECEIPT_TEMPLATE.json in output directory, never assert
   independence unless true and attributable. Each operator_actions entry
   records id, planned and actual argv/cwd, environment, UTC times, exit status,
   stdout/stderr digest, generated artifacts/absence, deviations. Include all
   counts, decision, mapping, witness, resource limits and score-admission
   comparisons (not assumed exact QPY equality across regeneration). Use
   retained public results at the historical head only as comparison evidence,
   not replacements. After writing final files, hash regular output files
   (excluding manifest itself) in a sorted complete SHA-256 manifest and return
   it with all receipts to #106 or agreed private channel. Record attribution
   out-of-band; self-digests cannot authenticate identity. Do not publish
   private machine identifiers, secrets, private paths or environment tokens;
   exchange full raw receipts securely if required and disclose any redaction.
   A hash mismatch after redaction must not be concealed.

## Claim boundary

The kit's checks can be performed by a maintainer but that is not WP5. Only
independently operated distinct-host receipts of actual fresh regeneration,
with disclosures and review, can qualify for bounded external reproduction.
Replay and preparation alone leave BLOCKED_UNVERIFIED. Resource limits,
original evidence, WP1-B design-only hold, WP2-B independence, VQ-01 separation
and draft/unmerged PR remain unchanged. No commercial utility claim.
