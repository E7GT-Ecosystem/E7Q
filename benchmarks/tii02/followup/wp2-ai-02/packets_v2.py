# SPDX-License-Identifier: Apache-2.0
"""Versioned *public pilot correction*, not the held-out WP2-AI-02 corpus."""
import argparse
import copy
import hashlib
import json
from pathlib import Path

PUBLIC_PRIOR = "ed8f0f417ea13d61ccb64e480e869b4e02ed5713b203da0d70223451120ef582"
FORBIDDEN_KEYS = {"would_admit", "score_published", "oracle", "answer_key",
                  "expected_admission", "expected_decision", "admit"}
SHARED_FIELDS = ("source", "emitted", "projection", "mapping", "counts",
                 "transpile_options", "parameters", "shots", "seed_simulator",
                 "baseline_console")


def strict_load(raw):
    def pairs(items):
        result = {}
        for k, v in items:
            if k in result:
                raise ValueError(f"duplicate JSON key: {k}")
            result[k] = v
        return result

    def constant(s):
        raise ValueError(f"nonfinite JSON value: {s}")

    return json.loads(raw, object_pairs_hook=pairs, parse_constant=constant)


def reject_answer_keys(value):
    """Key scan only: free text and answer leakage still need isolated review."""
    if isinstance(value, dict):
        for k, v in value.items():
            if k in FORBIDDEN_KEYS:
                raise ValueError(f"reviewer answer/admission field present: {k}")
            reject_answer_keys(v)
    elif isinstance(value, list):
        for item in value:
            reject_answer_keys(item)


def ordinary_log(value, path=()):
    """Lossless conventional key-path/value log; arrays and empty objects are values."""
    if isinstance(value, dict) and value:
        for k, v in value.items():
            yield from ordinary_log(v, path + (k,))
    else:
        yield {"field_path": list(path), "value": copy.deepcopy(value)}


def reconstruct(log):
    """Reconstruct JSON data, not original byte encoding or authenticated identity."""
    result = {}
    for entry in log:
        path, v = entry["field_path"], entry["value"]
        if not path or any(not isinstance(k, str) for k in path):
            raise ValueError("expected nonempty string field path")
        cur = result
        for k in path[:-1]:
            if k not in cur:
                cur[k] = {}
            if not isinstance(cur[k], dict):
                raise ValueError("conflicting field paths")
            cur = cur[k]
        if path[-1] in cur:
            raise ValueError("duplicate field path")
        cur[path[-1]] = copy.deepcopy(v)
    return result


IDENTITY_GUIDE = {
    "original_qpy": {
        "source": "source.sha256 commits decoded source.qpy_base64 bytes",
        "emitted": "emitted.sha256 commits decoded emitted.qpy_base64 bytes",
    },
    "exported_openqasm2_unitary_prefix": {
        "source": "projection.source UTF-8 bytes; projection.refs[0] is declared projection commitment",
        "emitted": "projection.emitted UTF-8 bytes; projection.refs[1] is declared projection commitment",
        "receipt_refs": "receipt provenance.source_refs names exported projection representations, not original QPY bytes",
    },
    "correspondence": "These are distinct representation roles. Labels are not validation; assess correspondence and declared mapping separately. A digest or matching receipt reference is not authentication or proof of semantic equivalence.",
}


def render_pair(common, receipt):
    """Equal semantic facts. Ordinary gets a full flat execution log;
    structured gets the original nested receipt, not additional checker evidence.
    Does not repair inconsistent bytes, synthesize missing evidence or score responses.
    """
    reject_answer_keys(common)
    reject_answer_keys(receipt)
    if not isinstance(receipt, dict) or not receipt:
        raise ValueError("public pilot correction expects a nonempty receipt object")
    if {"wrapped_execution_log", "structured_receipt"} & set(common):
        raise ValueError("common contains arm-specific evidence")
    ordinary, structured = copy.deepcopy(common), copy.deepcopy(common)
    ordinary["wrapped_execution_log"] = list(ordinary_log(receipt))
    structured["structured_receipt"] = copy.deepcopy(receipt)
    if reconstruct(ordinary["wrapped_execution_log"]) != structured["structured_receipt"]:
        raise ValueError("receipt facts are unequal")
    return ordinary, structured


def public_packets(raw):
    if hashlib.sha256(raw).hexdigest() != PUBLIC_PRIOR:
        raise ValueError("not the exact public historical prior; private corpus not supported by this CLI")
    report = strict_load(raw)
    tasks = []
    for i, row in enumerate(report["rows"]):
        common = {k: copy.deepcopy(row[k]) for k in SHARED_FIELDS}
        common.update({k: copy.deepcopy(report[k]) for k in
                       ("criterion", "direct_config", "versions", "qedc")})
        # Keep observed numeric score, omit the experimental admission hint.
        common["baseline_observation"] = {
            "score": row["A"]["score"],
            "scope": "ordinary baseline observed score; not a claim-admission decision",
        }
        common["evidence_identity_guide"] = copy.deepcopy(IDENTITY_GUIDE)
        receipt = row["C"]["raw"]
        common["observations"] = {"direct": copy.deepcopy(row["B"]["raw"]),
                                  "wrapped_backend": copy.deepcopy(receipt["payload"]["raw_result"])}
        ordinary, structured = render_pair(common, receipt)
        for label, content in zip(("X", "Y") if i % 2 == 0 else ("Y", "X"),
                                  (ordinary, structured)):
            tasks.append({"task": f"{i+1:02d}-{label}", "content": content})
    return {"edition": "wp2-ai-02-public-packet-correction/1",
            "scope": "public historical preparation control only; known answers and visible format; not WP2-AI-02 evaluation",
            "prior_sha256": PUBLIC_PRIOR, "tasks": tasks}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("prior", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    output = public_packets(args.prior.read_bytes())
    # No overwrite of earlier packets or private corpus.
    with args.output.open("x", encoding="utf-8") as file:
        json.dump(output, file, indent=2, allow_nan=False)
        file.write("\n")


if __name__ == "__main__":
    main()
