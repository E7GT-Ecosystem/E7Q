# Preparation-only checks (maintainer, 2026-12-27)

Ran local CPython 3.12.16 with jsonschema 4.26.0: Draft202012Validator.check_schema
on commitments.schema.json passed; decoded 18 source/emitted raw UTF-8 byte
refs matched length and SHA-256; policy raw-file SHA-256 matched example pin;
inspected 19 vectors for raw root status and permissive JSON Schema shape.
No policy code exists; no acceptance tests or QCEC execution performed.

Normal root-matching examples shape-valid. Expected shape-rejections: E06
(short completion), E10 (short role list), E19b (bool byte length). E08
truncated completion failed JSON parse. Deliberately shape-valid adversarial
vectors E03/E04/E05/E06b/E07/E09/E10b/E12/E18/T01 do not establish correct
policy outcomes. E19 duplicate key was **accepted by permissive json.loads +
schema shape check**, even with matching raw root: explicit negative evidence
of why strict decoding before schema validation is a required independent
control. Root statuses E01/E02 missing; E04/E05/E08/E12 mismatched; T01 matched.
This is inspection of prepared input properties, not a 19/19 result.

Ran `python e7q/scripts/check_licensing_boundary.py` in the workspace
against the existing clean local checkout 626a1e09d47aa65abfa5bed6f681511dda4525fa:
PASS (declared scope only; not rights certification). This was not a full
regression or exact PR head suite; proposed commit only adds documentation
and data outside protected paths. Exact source pins verified via GitHub blob
metadata at the parent; source lock blob matched local file. No independent
review, clean-host execution, actual custodian channel or new quantum result.
