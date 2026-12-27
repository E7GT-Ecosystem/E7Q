# SPDX-License-Identifier: Apache-2.0
"""Focused prospective capture regression; no QED-C cohort rerun."""
import copy
import io
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tii01"))
import run as t
from experiment import capture_fresh_baseline, mark_blocked
from qiskit import QuantumCircuit


class CaptureOrderTests(unittest.TestCase):
    def circuit(self, n):
        circuit = QuantumCircuit(n, 1)
        circuit.h(0)
        circuit.measure(0, 0)
        return circuit

    def test_out_of_domain_retains_pair_before_score_fails(self):
        source, emitted = self.circuit(5), self.circuit(5)
        row, checkpoints, log = {"status": "BLOCKED", "score_published": None}, [], io.StringIO("fixture log")
        with patch.object(t, "baseline", return_value=(emitted, {"0": 128, "1": 128}, {"optimization_level": 2}, 0.01)):
            try:
                capture_fresh_baseline(row, source, t, 2, log, lambda: checkpoints.append(copy.deepcopy(row)))
            except ValueError as exc:
                self.assertIn("outside bounded circuit domain", str(exc))
                mark_blocked(row, exc)
            else:
                self.fail("five-qubit score should be blocked")
        self.assertEqual(len(checkpoints), 2)
        self.assertEqual(checkpoints[0]["capture_stage"], "source_captured")
        self.assertEqual(checkpoints[1]["capture_stage"], "pair_captured")
        self.assertNotIn("score", checkpoints[1])
        self.assertEqual(t.restore(row["source"]), source)
        self.assertEqual(t.restore(row["emitted"]), emitted)
        self.assertEqual(row["counts"], {"0": 128, "1": 128})
        self.assertEqual(row["baseline_console"], "fixture log")
        self.assertEqual(row["status"], "BLOCKED")
        self.assertIsNone(row["score_published"])
        self.assertFalse(row["B"]["admit"])
        self.assertFalse(row["C"]["admit"])

    def test_baseline_failure_retains_source_only(self):
        source = self.circuit(4)
        row, checkpoints = {}, []
        with patch.object(t, "baseline", side_effect=RuntimeError("fixture baseline failure")):
            with self.assertRaises(RuntimeError) as raised:
                capture_fresh_baseline(row, source, t, 1, io.StringIO(), lambda: checkpoints.append(copy.deepcopy(row)))
        mark_blocked(row, raised.exception)
        self.assertEqual(len(checkpoints), 1)
        self.assertEqual(t.restore(row["source"]), source)
        self.assertNotIn("emitted", row)
        self.assertIsNone(row["score_published"])
        self.assertFalse(row["C"]["admit"])

    def test_in_domain_score_retains_pair_and_does_not_admit(self):
        source, emitted = self.circuit(4), self.circuit(4)
        row, checkpoints = {"score_published": None}, []
        with patch.object(t, "baseline", return_value=(emitted, {"0": 128, "1": 128}, {}, 0.01)):
            result = capture_fresh_baseline(row, source, t, 1, io.StringIO(), lambda: checkpoints.append(copy.deepcopy(row)))
        self.assertIs(result, emitted)
        self.assertEqual(t.restore(row["source"]), source)
        self.assertEqual(t.restore(row["emitted"]), emitted)
        self.assertAlmostEqual(row["score"], 1.0)
        self.assertIsNone(row["score_published"])
        self.assertNotIn("score", checkpoints[-1])

    def test_emitted_serialization_failure_preserves_baseline_metadata(self):
        source, emitted = self.circuit(4), self.circuit(4)
        row = {}
        original = t.capture
        def capture(circuit):
            if circuit is emitted:
                raise RuntimeError("fixture serialization failure")
            return original(circuit)
        with patch.object(t, "baseline", return_value=(emitted, {"0": 256}, {"optimization_level": 1}, 0.01)), patch.object(t, "capture", side_effect=capture):
            with self.assertRaises(RuntimeError) as raised:
                capture_fresh_baseline(row, source, t, 1, io.StringIO(), lambda: None)
        mark_blocked(row, raised.exception)
        self.assertEqual(t.restore(row["source"]), source)
        self.assertEqual(row["capture_stage"], "baseline_returned")
        self.assertNotIn("emitted", row)
        self.assertEqual(row["counts"], {"0": 256})
        self.assertIsNone(row["score_published"])


if __name__ == "__main__":
    unittest.main()
