# Issue #110 — CSS-only candidate and rerun handoff

**Status: CANDIDATE / BROWSER QA BLOCKED_UNVERIFIED.** Maintainer correction, not operator acceptance. Owner-supplied operator summary for original frozen revision c78c084e49138e8857fac810cdc15923e5ac6d03 and runner b4eaa93a2ab1527b4a92504aa7806ec9655c659c: 2 browser controls PASS (historical / desktop), 320px document overflow FAIL, 14 NOT_RUN. Original artifact, runner and negative result retained. The named E7Q-110-review.md and E7Q-110-evidence.zip have not been independently received/verified. No attribution of independent validation pending evidence and disclosures.

## Candidate

Artifact source: `48d190b86285b1a65e32e15453621f468ef9d1bc`; runner: `4ca60ce002095eb3b776f32d78db03687f8ccedd`. Exactly one presentation-only rule added to index.template.html:
```css
#mode, #report-hash { overflow-wrap: anywhere; }
```
Suspected long uninterrupted digest text; exact overflowing element not established. No clipping, hiding, hash truncation, viewport change, content change or semantic/authority change. Existing historical fixture and engine bytes unchanged. No protected APIs, IR, provider semantics or VQ-01 work.

Reconstruct from the exact artifact commit, using the existing `python build.py` in benchmarks/tii02/followup/studio/malta-offline. The generated HTML is not stored in Git; verify these SHA-256 commitments:

| File | SHA-256 |
|---|---|
| index.template.html | fafd18cc13332b5c662b45e33ad1c34277af8677814a777f6442500e1c0ef58b |
| E7Q_Offline_Intake_Studio.html | 3e82a69f2bc9185145598ea66a724d173de3d5b1cb58f0c2dcb96b399569a6d5 |
| historical.json | ddbb327cbffc09be3791a0ef66b85dba067c610a710569f50d5ca335e832ceb0 |
| engine.js | 396db2d868c13827220c519a6c80bcad618513e1d90b9112ebdb1555b88f0838 |
| test_browser.js | 1427b1399a54c835cbdf2e50e9f25ea16af92f2d4f5cdcb0ee81bb9be876b9c3 |
| qa-110/browser_qa_runner.cjs | 6ca04a34644d339ee34eccbde59060e999559b1645b831dd80d49e58948e11fa |

Maintainer checks (Node 24.24.0 installation): 23/23 engine tests; report-generation DOM-stub suite PASS; exact generated HTML byte-diff is only CSS insertion; confirmed baseline/candidate pins pass on correct files and reject cross-version HTML; 17-control names unchanged. Runner edits only source pin, HTML digest and explanatory comment. Candidate preflight READY, 3/3 artifact pins, no browser launched (receipt SHA-256 `6541c9fa7ea11d95ec9ffd525e7ec763e8b5d1a84a65d0cd968af1be422c08cd`). Local original runner attempt BLOCKED_UNVERIFIED, 0 pass/0 fail/17 not run (system Chromium launcher binary missing; receipt SHA-256 `174479a89135cb4109042660785e8b3de73a56487983c6f3f4ad2c4721358138`). These are maintainer-local digests, not external operator evidence.

## Operator instructions

Use approved host, original sandbox and offline settings. Obtain source from exact commit and build, copy the candidate runner from exact runner commit into a separate directory. Do not mix old and new artifacts or overwrite original run. From parent of candidate/ and qa-110/ directories:
```sh
node qa-110/browser_qa_runner.cjs --root ./candidate --out ./candidate-preflight --preflight-only
node qa-110/browser_qa_runner.cjs --root ./candidate --out ./candidate-receipt
```
Optional explicit approved `--browser /path/to/chromium`. Return all 17 outcomes; preserve fail-fast negative evidence. Require all 17 PASS plus manual visual review of full untruncated digests, mobile/desktop screenshots, keyboard/focus/status and real downloads. Verify offline configuration and report actual host methods; scope is not accessibility or isolation certification. No selective retries. If layout fails, retain original receipt, optionally collect a separately labelled diagnostic using element bounding rectangles and document/client/scroll widths, not a substitute for suite. Report any remaining defect with viewport and screenshot. Return nonconfidential receipt, manifest, notes and affiliation/conflict disclosure through approved channel. No confidential files on GitHub.

Production integration BLOCKED; PR #103 draft/unmerged; WP2-B, WP5 and VQ-01 independent. No publishing or automatic release even after a successful rerun.
