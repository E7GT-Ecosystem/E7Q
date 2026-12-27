# Maintainer preparation checkpoint — no independent execution

Exact parent 2440e9c1694e4233e4a99e32819f014476b027f2.
Verified source blob metadata via GitHub against both historical 9c5e245...
and corrected 96822b5... heads; two experiment.py blobs differ as expected.
Historical capture test absent (not expected). Local archived prior gzip
Git blob matches both heads, compressed SHA-256 and decompressed SHA-256
match PINS.json. Local lock blob and SHA-256 match both heads. No independent
download/clean-host dependency resolution; version lock, not wheel manifest.

Ran preflight using local CPython 3.12.16 existing maintainer venv,
E7Q checkout 626a1e09d47aa65abfa5bed6f681511dda4525fa (intentionally
**not** the historical or corrected revision) and QED-C checkout
8e010fecf3e03ca8056c554a5a38ca7a49d0e7b3, clean tracked trees.
Required thread/PYTHONPATH values set. This is a negative smoke test of the
new preparation utility, not a WP5 benchmark.

| Check | Observed |
|---|---|
| historical preflight | BLOCKED_PREFLIGHT; exit 2; 78/87 preparation predicates |
| corrected preflight | BLOCKED_PREFLIGHT; exit 2; 78/88 preparation predicates |
| both blocked receipts | no prior.json or command-plan.json; quantum_execution NOT_RUN |
| repeat using existing output | refused, exit 2 |
| output inside source checkout | refused, exit 2; no directory created |
| source trees | no changes |
| licensing-boundary check in clean local E7Q checkout | PASS (declared scope, not rights certification) |

Failure predicates: exact E7Q head, missing TII-02 runner/source blobs and
prior evidence in the deliberately mismatched checkout; also missing corrected
capture test in corrected mode. QED-C/current local version and environment
predicates passed (not independent or fresh). Full positive preflight and
generated plan execution remain untested; exact historical and corrected Git
objects were not locally available. The tool's failure-path checks are not
evidence of quantum correctness, live operator independence, new resource
enforcement or admission. No installed dependency bytes/wheel hashes verified.
No source, protected IR, policy, fixture or existing evidence changed. Keep WP5
BLOCKED_UNVERIFIED, production integration blocked, PR #103 draft/unmerged,
WP2-B and VQ-01 independent.
