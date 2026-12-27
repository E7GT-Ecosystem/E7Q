# E7Q Assurance Studio — M1 offline demonstrator

Owner-authorised public-safe demonstration, Issue #108, draft PR #103.
Parent 1326c9e14ed973e64ca28dd5fee7c3a371ab39e7. New standalone public
benchmark visualisation only (Apache-2.0 for original demo code; existing
documentation terms preserved); not a commercial IR adapter. Do not copy
future commercially designated implementation into this public directory.

**Download index.html from the pinned commit and open it locally in a modern
browser.** No server, install, cloud account, dependency or network needed.
Interactive case selectors, evidence tabs, byte-check button, receipt-display
switch and downloadable JSON. Browser digest capability required for button;
if unavailable the UI explicitly reports that limitation. Nothing uploaded,
no provider job, no actual semantic assessment, no production permission.
The pinned source link opens GitHub only if the user chooses it.

Three actual selected WP4 historical rows at 9c5e245a7ed9b5c44b4e456faacf893a5fbc4331:
QUOPS BR s2 L2 preserved (.94140625 admitted), QUOPS RR s2 L2 refuted
(.90234375 observed but withheld, coherent witness output fidelity about
2.50e-33), AE counting3 .75 L2 BLOCKED (five qubits vs cap of four; historical
capture defect leaves both raw circuit bytes missing). Not a prevalence sample.
Data drawn from exact published followup.json.gz, Git blob
28e634536e785484d880987c38f3835afb87c389 and raw report SHA-256
09cf902240d3745feb3203db8751a80d634ae1230ffcff0ce33529fb281b93eb.
No fabricated scores or recovered missing artifacts. The selected-row JSON
extract is a new canonical rendering with exact row values and selected report
context, not original whole report bytes; each extract digest is separately
embedded. Self-digests cannot authenticate custody. Browser checks only byte
commitments and recorded projection ref equality, not semantic equivalence,
or whole-report custody. All actual QPY bytes for two assessed rows are
embedded in the extract. Receipt ordinary field log reconstructs same facts,
not a new independent reviewer trial. No confidential evaluator data.

## Rebuild and QA

    gzip -dc /path/to/exact-pinned/benchmarks/tii02/evidence/followup.json.gz > /tmp/e7q-followup.json
    python -B build.py /tmp/e7q-followup.json --output /tmp/studio.html
    cmp /tmp/studio.html index.html
    node smoke.mjs
    python -B test_studio.py /tmp/e7q-followup.json --chromium /path/to/chromium

Build requires Python standard library. The template is source, index.html
generated deliverable. Smoke test uses a stub DOM and Node webcrypto; does
not verify layout or actual browser APIs. Optional browser QA script needs
installed Playwright and Chromium; no external data, only local file.
The maintainer browser binary was unavailable; browser visual and actual
download/interaction QA must be completed on the rehearsal laptop.
See PREPARATION_CHECKS.md for exact bounded checks and limitations.

Planned commercial pilot package in PILOT_PACKAGE.md and meeting walkthrough
in MEETING_RUNBOOK.md. No offer issued, no payment or binding terms, no named
customer, official approval, integration, or certification. WP1-B production
hold remains; WP2-B, WP5 and VQ-01 independent. PR #103 draft/unmerged.

Rehearsal iteration: case navigation, evidence-chain display and checksum
sidecar. Full browser QA still open (see PREPARATION_CHECKS.md).
MALTA_READINESS.md records the provisional rolling 4–8 week plan.
Commercial financial terms are owner-approval material, held separately
from this public repository.
