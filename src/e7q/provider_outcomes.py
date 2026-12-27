# SPDX-License-Identifier: Apache-2.0
"""Additive provider vocabulary; not a provider authentication or execution API."""
from dataclasses import dataclass
from enum import StrEnum


class Availability(StrEnum):
    AVAILABLE = "AVAILABLE"
    PAUSED = "PAUSED"
    OFFLINE = "OFFLINE"
    UNKNOWN = "UNKNOWN"


class Admission(StrEnum):
    NOT_ASSESSED = "NOT_ASSESSED"
    ADMITTED = "ADMITTED"
    INVALID_INPUT = "INVALID_INPUT"
    UNSUPPORTED_CAPABILITY = "UNSUPPORTED_CAPABILITY"
    RESOURCE_REFUSED = "RESOURCE_REFUSED"


class Validation(StrEnum):
    NOT_VALIDATED = "NOT_VALIDATED"
    DRY_RUN_ACCEPTED = "DRY_RUN_ACCEPTED"
    DRY_RUN_REJECTED = "DRY_RUN_REJECTED"


class Execution(StrEnum):
    NOT_SUBMITTED = "NOT_SUBMITTED"
    SUBMITTED = "SUBMITTED"
    EXECUTED = "EXECUTED"
    FAILED = "FAILED"
    CANCELLED = "CANCELLED"
    UNKNOWN = "UNKNOWN"


class Retrieval(StrEnum):
    NOT_RETRIEVED = "NOT_RETRIEVED"
    RESULT_RETRIEVED = "RESULT_RETRIEVED"
    RETRIEVAL_FAILED = "RETRIEVAL_FAILED"


@dataclass(frozen=True)
class ProviderOutcome:
    """Independent observations; unavailable now does not erase historic results.

    A dry run is never itself evidence of submission, execution or retrieval.
    This record is a vocabulary only; callers must retain evidence separately.
    """
    availability: Availability = Availability.UNKNOWN
    admission: Admission = Admission.NOT_ASSESSED
    validation: Validation = Validation.NOT_VALIDATED
    execution: Execution = Execution.NOT_SUBMITTED
    retrieval: Retrieval = Retrieval.NOT_RETRIEVED

    def __post_init__(self):
        for name, kind in (("availability", Availability), ("admission", Admission),
                           ("validation", Validation), ("execution", Execution),
                           ("retrieval", Retrieval)):
            if not isinstance(getattr(self, name), kind):
                raise TypeError(f"{name} must be {kind.__name__}")
        if self.retrieval is Retrieval.RESULT_RETRIEVED and self.execution is not Execution.EXECUTED:
            raise ValueError("retrieved result requires recorded execution")
