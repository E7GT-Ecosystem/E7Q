# Independent review and reproduction request (open)

Reviewer: please disclose affiliation, prior exposure, and whether you authored any code or evidence. No external review result is implied by this request. For the utility pilot see PROTOCOL.md WP2. Return one row per task: reviewer pseudonym, exact commit, task ID, assignment, decision PASS/FAIL/UNDETERMINED, score ADMIT/WITHHOLD, source/emitted digest, checker/criterion/config, missing or tampered fields, evidence pointers, elapsed seconds, confidence, prior exposure and limitations. Do not consult published answers during the task. Because the pilot packets derive from public evidence and visibly differ, use them to test task instructions only; independent unseen case trial still requires separately held answer keys and independent coordination. No booking or reviewer appointment has been made.

Independent operator: use a distinct machine and a fresh environment (Linux supports POSIX RLIMIT_AS), Python >=3.11, preferably exact recorded 3.12.16; record actual version, OS, CPU, core count, memory and process environment. Checkout PR #103 exact evidence head (report full SHA) and QED-C 2.0.11 at 8e010fecf3e03ca8056c554a5a38ca7a49d0e7b3; tracked checkout must be clean. Pin checkout provenance rather than relying on top-level package version. From E7Q repository root, set QEDC path, use fresh venv; lock and source commits are separate.
```sh
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install -r benchmarks/tii01/requirements-qedc.txt
python -m pip install --no-deps -e "$QEDC" -e .
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONPATH="$PWD/src" PYTHONDONTWRITEBYTECODE=1
git rev-parse HEAD; git -C "$QEDC" rev-parse HEAD
python -V; python -m pip freeze
mkdir -p independent-output
gzip -dc benchmarks/tii02/evidence/overhead-corrected.json.gz > independent-output/prior.json
sha256sum independent-output/prior.json
timeout --kill-after=5s 90s python -B benchmarks/tii02/replay_phase1.py independent-output/prior.json --output independent-output/replay.json
timeout --kill-after=5s 240s python -B benchmarks/tii01/run.py --qedc-root "$QEDC" --output independent-output/tii01.json
timeout --kill-after=5s 240s python -B benchmarks/tii02/run_overhead.py --qedc-root "$QEDC" --output independent-output/phase1.json
timeout --kill-after=5s 240s python -B benchmarks/tii02/followup/experiment.py --prior independent-output/prior.json --qedc-root "$QEDC" --output independent-output/followup.json
timeout --kill-after=5s 90s python -B benchmarks/tii02/followup/tamper.py independent-output/prior.json --output independent-output/tamper.json
sha256sum independent-output/*.json
```
For each command preserve stdout/stderr and exit status; do not retry selectively. Record any dependency/build failures, deviations, unsupported cases, quota limits or timeouts. Do not overwrite developer artifacts. An independent operator must return their own generated artifacts, semantic decisions, mapping and witness comparison (not exact QPY byte equality across separate generation), timestamps, digest manifest and a signed or otherwise attributable statement of machine/operator independence. Report inability to execute explicitly. Lock is version-pinned, not a fully hash-pinned/offline wheel kit. No provider submissions. Distinguish replay-only from fresh execution and disclose timing differences; actual external reproduction and independent reviewer usefulness remain open.
