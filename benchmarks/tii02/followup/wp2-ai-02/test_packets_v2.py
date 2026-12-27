# SPDX-License-Identifier: Apache-2.0
"""Preparation controls on known public historical data only."""
import argparse
import base64
import copy
import hashlib
import json
from pathlib import Path
import unittest
import packets_v2 as v2

PRIOR = None


class Controls(unittest.TestCase):
    def setUp(self):
        self.raw = PRIOR.read_bytes()
        self.report = json.loads(self.raw)
        self.packets = v2.public_packets(self.raw)

    def test_pairs_equal_information(self):
        self.assertEqual(len(self.packets["tasks"]), 16)
        for i, row in enumerate(self.report["rows"]):
            pair = [copy.deepcopy(t["content"]) for t in self.packets["tasks"][2*i:2*i+2]]
            ordinary, structured = pair
            self.assertEqual(v2.reconstruct(ordinary.pop("wrapped_execution_log")), row["C"]["raw"])
            self.assertEqual(structured.pop("structured_receipt"), row["C"]["raw"])
            self.assertEqual(ordinary, structured)
            self.assertEqual(ordinary["observations"]["direct"], row["B"]["raw"])

    def test_representation_hashes_and_mapping(self):
        for t in self.packets["tasks"]:
            c = t["content"]
            for j, k in enumerate(("source", "emitted")):
                self.assertEqual(hashlib.sha256(base64.b64decode(c[k]["qpy_base64"], validate=True)).hexdigest(), c[k]["sha256"])
                expected = "sha256:" + hashlib.sha256(c["projection"][k].encode()).hexdigest()
                self.assertEqual(expected, c["projection"]["refs"][j])
                self.assertNotEqual(c[k]["sha256"], expected.removeprefix("sha256:"))
            receipt = c.get("structured_receipt") or v2.reconstruct(c["wrapped_execution_log"])
            self.assertEqual(receipt["provenance"]["source_refs"], c["projection"]["refs"])
            self.assertEqual(c["evidence_identity_guide"], v2.IDENTITY_GUIDE)

    def test_no_admission_hint_and_actual_checker_fail_retained(self):
        for t in self.packets["tasks"]:
            v2.reject_answer_keys(t["content"])
            self.assertNotIn("A", t["content"])
        for t in self.packets["tasks"][-2:]:
            c = t["content"]
            receipt = c.get("structured_receipt") or v2.reconstruct(c["wrapped_execution_log"])
            self.assertEqual(receipt["payload"]["outcome"]["status"], "FAIL")
            self.assertEqual(c["baseline_observation"]["score"], self.report["rows"][-1]["A"]["score"])
            self.assertTrue(self.report["rows"][-1]["A"]["would_admit"])  # historical observation untouched

    def test_flat_log_round_trip_arrays_and_empty_object(self):
        original = {"a/b": {"~": {}, "items": [None, 1, True, {"x": "y"}]}, "z": []}
        self.assertEqual(v2.reconstruct(list(v2.ordinary_log(original))), original)

    def test_fail_closed_on_wrong_public_prior_duplicate_or_answer(self):
        with self.assertRaises(ValueError):
            v2.public_packets(self.raw + b"\n")
        with self.assertRaises(ValueError):
            v2.strict_load(b'{"x":1,"x":2}')
        with self.assertRaises(ValueError):
            v2.render_pair({"nested": {"would_admit": True}}, {"receipt": 1})
        with self.assertRaises(ValueError):
            v2.render_pair({"observations": []}, {"oracle": "PASS"})


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("prior", type=Path)
    args = parser.parse_args()
    PRIOR = args.prior
    unittest.main(argv=[__file__], verbosity=2)
