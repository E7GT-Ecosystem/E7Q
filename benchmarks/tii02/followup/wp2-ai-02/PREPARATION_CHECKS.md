# Packet correction preparation — 2026-12-27

Exact parent 28e720f2140a0084e2191209aff0284457f9fa8d. Original public
reviewer_packets.py Git blob ad14a272925aae735e43d7d184f1b401e4d6124d
matches GitHub and local. Public uncompressed prior SHA-256
ed8f0f417ea13d61ccb64e480e869b4e02ed5713b203da0d70223451120ef582.
Local original uncompressed reviewer packet SHA-256 unchanged
4a5dc11954c49ccb4ae9fa5af6cdd4680d124ba166e78dbfbbb5da9831eae3d8.
No new receipt or historical source modified. No private deliverables read.

Ran with existing local Python 3.12.16 environment:
`python -B test_packets_v2.py <public-prior.json>`: 5/5 PASS.
- 8 pairs / 16 packets: common evidence exactly equal; ordinary full-log
  reconstructs original nested receipt and structured retains full receipt.
- QPY raw bytes and OpenQASM UTF-8 bytes match respective declared digests;
  explicit distinct namespaces and receipt projection refs; this is byte
  binding only, not a fresh correspondence/matrix equivalence check.
- Shared would_admit removed from both arms, baseline score retained, real
  last-case checker FAIL retained; historical hint unchanged.
- Round-trip structured field log incl arrays, special path keys, empty dicts.
- Reject wrong prior, duplicate JSON key, answer/admission field.
Generated twice using `python -B packets_v2.py <public-prior.json> --output <new-path>`
and cmp: byte-identical output SHA-256
4e40decfd37d11063b0f56fa5671af3c432ab4d7c95af1f6121566541723ff93.
Generated public packets not committed (regenerate from exact published
prior with this versioned script); no evaluation from these known answers.
Original generator, evidence and published v1 packets unchanged.
Licensing boundary check in local clean E7Q checkout
626a1e09d47aa65abfa5bed6f681511dda4525fa PASS (declared scope only).
No protected implementation, no full suite or positive private corpus
rendering tests; no new model/QCEC calls or independent verification.
Key scan does not detect answer leakage in free text; private null/partial
receipt adapter, independent custody, corpus/scoring/model pins, full
parity and leakage checks remain pre-execution obligations. These 5 checks
are preparation controls, not evidence of utility.
