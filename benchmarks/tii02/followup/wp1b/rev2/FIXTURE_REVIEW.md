# Fixture preparation and next verification gate

Frozen review-input edition: SHA256SUMS. Public maintainer-authored keys (not an
independent hidden key). Nine quantum input pairs in semantic-fixtures.json
(three preserved including phase and CRLF, two unitary refutations plus
alternate I/Z witness, one terminal map mismatch, one H256 score fixture,
one deliberately unsupported reset). Analytical derivation in each record.
No actual Qiskit, QCEC, matrix-check, simulator, admission or ledger run in this
revision. H256 has only synthetic counts. Exact bytes are the decoded JSON
strings encoded UTF-8, including CRLF. No normalization before hashing.

Nineteen binding-layer vectors in example.json: exact raw request/completion
strings, synthetic out-of-package expected roots and source/emitted object bytes.
The two base controls deliberately lack required fresh evidence, so the correct
admission answer remains WITHHELD. E04/E05 rehash coordinated substitutions;
E06b/E10b are schema-shaped role replacements; E07 duplicates a case;
E19 has a matched raw root for invalid strict JSON. T01 deliberately replaces
both expected roots; matching bindings do not establish origin, and this
synthetic record remains withheld for missing required evidence. Never count
T01 as a successful attack rejection. These are preparation fixtures, not a
validator or production gate. Run independent strict parsing, policy inventory
and semantic checks only in a separately approved implementation experiment.

Remaining rev1 prospective controls / exact construction rules before any
implementation experiment (freeze resulting bytes and independently adjudicated
key; no credit until then):

| Control | Fixture construction / acceptance obligation |
|---|---|
| P01–P04, S01–S03, E13 | Generate full existing IR/projection/check receipts from the exact frozen source pairs, independently adjudicate terminal map and operator; form completed commitments from independently captured bytes. P04 use only H256 exact synthetic observation. |
| P05 | Deferred; no optional role admitted in rev2. |
| E11/O05 | Substituted worker resource receipt after recomputing local self-IDs; independently force parent deadline, memory refusal, startup failure with reaping, no semantic FAIL inferred. |
| E14/E15 | On S01 normalized witness: replace with wrong dimension, NaN component, zero vector, wrong fidelity=1, or omit; for wrong wire order use non-symmetric two-wire altered pair independently selected and frozen. |
| E16 | Inject independently recorded checker disagreement or no-information fixture via approved test isolation only; no override accepted from untrusted input. |
| E17 | H256 change counts to 129/127, shot metadata to 255, seed to 18, score to 0.9, or omit observation; withhold score, static scope separate. |
| O01/O02/O03 | Reset fixture; other out-of-domain syntax/width, QPY without checked correspondence, missing required F2 result; preserve original bytes. |
| O04/O06/O08 | Exercise each declared bound at limit and limit+1, path traversal/override attempts, serial worker ceiling, cancellation and parent deadline; no execution relaxation. |
| O07 | Production ledger and publication intentionally blocked; verify offline result never authorizes publish; future production tests require separate design. |

A frozen positive candidate is not a verified positive packet. The frozen
inputs do not yet include actual completed IR graphs, worker observations,
independent answer key, clean-host dependency artifacts or full hostile
resource fixtures. Do not mark the D5 implementation acceptance gate complete.
Independent reviewer must check numerical guard band, prefix-to-QASM feasibility,
schema and role enforcement, dependencies, and whether any control would pass
for the wrong reason before approving even an offline implementation.
