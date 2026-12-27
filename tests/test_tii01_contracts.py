import hashlib
import json
from pathlib import Path
import pytest
from e7q.provider_outcomes import Admission, Availability, Execution, ProviderOutcome, Retrieval, Validation

FIXTURES = Path(__file__).resolve().parents[1] / "benchmarks/tii01/fixtures"

def test_outcome_axes():
    dry = ProviderOutcome(validation=Validation.DRY_RUN_ACCEPTED)
    assert dry.execution is Execution.NOT_SUBMITTED
    assert dry.retrieval is Retrieval.NOT_RETRIEVED
    historic = ProviderOutcome(availability=Availability.OFFLINE, execution=Execution.EXECUTED,
                               retrieval=Retrieval.RESULT_RETRIEVED)
    assert historic.availability is Availability.OFFLINE
    assert historic.retrieval is Retrieval.RESULT_RETRIEVED
    assert ProviderOutcome(availability=Availability.PAUSED).admission is Admission.NOT_ASSESSED
    assert Admission.UNSUPPORTED_CAPABILITY != Admission.RESOURCE_REFUSED
    with pytest.raises(ValueError):
        ProviderOutcome(retrieval=Retrieval.RESULT_RETRIEVED)
    with pytest.raises(TypeError):
        ProviderOutcome(execution="EXECUTED")


def test_fixture_manifest_only():
    data = json.loads((FIXTURES / "openqasm3.json").read_text())
    assert data["status"] == "EXPECTED_ONLY_NO_ADMISSION_IMPLEMENTATION"
    assert (data["specification"], data["ast_distribution"], data["python_minimum"]) == ("3.1.0", "openqasm3==1.0.2", "3.11")
    cases = data["fixtures"]
    assert len({c["id"] for c in cases}) == len(cases)
    assert {c["expected"] for c in cases} == {"ADMITTED", "INVALID_INPUT", "UNSUPPORTED_CAPABILITY"}
    for c in cases:
        raw = c["source"].encode()
        assert bytes.fromhex(raw.hex()) == raw
        assert hashlib.sha256(raw).hexdigest() == c["sha256"]
    assert b"\r\n" in next(c["source"] for c in cases if c["id"] == "source-return").encode()


def test_published_evidence_commitments():
    import base64
    import gzip
    evidence = FIXTURES.parent / "evidence"
    report = json.loads(gzip.decompress((evidence / "qedc-report.json.gz").read_bytes()))
    assert report["versions"]["qiskit"] == "2.5.0"
    assert report["versions"]["qedcbench"] == "2.0.11"
    assert len(report["cases"]) == 9
    for case in report["cases"]:
        for side in ("source", "emitted"):
            raw = base64.b64decode(case[side]["qpy_base64"], validate=True)
            assert hashlib.sha256(raw).hexdigest() == case[side]["sha256"]
        result = case["assurance"]
        if result["gate"] != "PRESERVED":
            assert case["admitted_score"] is None
            assert result["oracle"]["witness"]["output_fidelity"] < 1e-8
        if case["kind"] == "upstream-kernel":
            assert result["qcec"]["payload"]["outcome"]["status"] == ("PASS" if result["gate"] == "PRESERVED" else "FAIL")
            assert result["direct_qcec"]["result"]["equivalence"] == result["qcec"]["payload"]["outcome"]["raw_verdict"]
    assert {c["id"] for c in report["cases"] if c["kind"] == "upstream-kernel" and c["assurance"]["gate"] == "VIOLATED"} == {
        "quops-c1_m1_br-L2", "quops-c1_m1_rr-L2", "ae-0.5-L2"}
    for edition in ("0.50.0", "0.52.0"):
        data=json.loads((evidence / f"ibm-{edition}.json").read_text())
        assert data["runtime"] == edition
        assert data["provider_jobs"] == 0
        top=data["routes"][0]
        assert top["processing_location"] == ("server" if edition=="0.50.0" else "client")
        for route in data["routes"]:
            for case in route["cases"]:
                assert case["execution"] == "NOT_SUBMITTED"
                assert case["validation"] == "NOT_VALIDATED"
                if case["mixed"] and edition=="0.52.0":
                    assert case["state"] == "REJECTED_BEFORE_INTERCEPT"
                else:
                    assert case["state"] == "REACHED_INTERCEPT"
