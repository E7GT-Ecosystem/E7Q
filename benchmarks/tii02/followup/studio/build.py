# SPDX-License-Identifier: Apache-2.0
"""Build a self-contained offline historical evidence viewer; never execute circuits."""
import argparse
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
HEAD = "9c5e245a7ed9b5c44b4e456faacf893a5fbc4331"
REPORT_PATH = "benchmarks/tii02/evidence/followup.json.gz"
REPORT_SHA = "09cf902240d3745feb3203db8751a80d634ae1230ffcff0ce33529fb281b93eb"
REPORT_GZIP_SHA = "144a1e50f48290816045cc8104543903ac70d3c873fd9f217465b852a22b3ce1"
REPORT_BLOB = "28e634536e785484d880987c38f3835afb87c389"
CASES = (
    ("quops-br-s2-d2-L2", "Preserved computation", "QUOPS BR · level 2"),
    ("quops-rr-s2-d2-L2", "Altered computation", "QUOPS RR · level 2"),
    ("ae-c3-a0.75-L2", "Outside supported domain", "Amplitude estimation · level 2"),
)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def compact(obj):
    return json.dumps(obj, ensure_ascii=True, sort_keys=True, separators=(",", ":"), allow_nan=False)


def build(raw):
    if sha(raw) != REPORT_SHA:
        raise ValueError("uncompressed public historical report pin mismatch")
    report = json.loads(raw)
    rows = {r["id"]: r for r in report["rows"]}
    packages = []
    for case, title, caption in CASES:
        row = rows[case]
        packet = compact({
            "schema": "e7q.assurance-studio.historical-extract/1",
            "scope": "Read-only selected historical report row. Not a new assessment, authenticated origin, hardware truth, production gate or publication authorization.",
            "report": {"repository": "E7GT-Ecosystem/E7Q", "commit": HEAD,
                       "path": REPORT_PATH, "compressed_git_blob": REPORT_BLOB,
                       "compressed_sha256": REPORT_GZIP_SHA, "uncompressed_sha256": REPORT_SHA},
            "context": {k: report[k] for k in ("scope", "qedc", "versions", "python",
                        "platform", "thread_environment", "criterion", "matrix_tolerance",
                        "limits", "runner_sha256")},
            "row": row,
        })
        packages.append({"id": case, "title": title, "caption": caption,
                         "packet": packet, "packet_sha256": sha(packet.encode("utf-8"))})
    data = compact({"cases": packages}).replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")
    template = (HERE / "studio.template.html").read_text()
    if template.count("__STUDIO_DATA__") != 1:
        raise ValueError("template must contain one data placeholder")
    return template.replace("__STUDIO_DATA__", data)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("uncompressed_public_report", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    a = parser.parse_args()
    with a.output.open("x", encoding="utf-8", newline="") as file:
        file.write(build(a.uncompressed_public_report.read_bytes()))


if __name__ == "__main__":
    main()
