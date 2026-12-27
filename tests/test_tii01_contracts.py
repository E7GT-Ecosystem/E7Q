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
