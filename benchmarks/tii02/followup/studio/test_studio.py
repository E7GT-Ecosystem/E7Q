# SPDX-License-Identifier: Apache-2.0
"""Read-only browser and data checks; no checker execution or provider connection."""
import argparse
import hashlib
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
import build

HERE = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("uncompressed_report", type=Path)
    parser.add_argument("--chromium", default="/usr/bin/chromium")
    parser.add_argument("--screenshots", type=Path)
    args = parser.parse_args()
    raw = args.uncompressed_report.read_bytes()
    report = json.loads(raw)
    html = (HERE / "index.html").read_text()
    assert html == build.build(raw), "bundled HTML must reproduce exactly"
    try:
        build.build(raw + b"\n")
        raise AssertionError("altered report accepted")
    except ValueError:
        pass
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=args.chromium, headless=True,
                                     args=["--no-sandbox", "--disable-dev-shm-usage"])
        context = browser.new_context(viewport={"width": 1440, "height": 1050}, accept_downloads=True)
        page = context.new_page()
        errors, network = [], []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("request", lambda r: network.append(r.url) if r.url.startswith(("http://", "https://")) else None)
        page.goto((HERE / "index.html").as_uri())
        data = page.locator("#data").text_content()
        payload = json.loads(data)
        for i, case in enumerate(payload["cases"]):
            packet = json.loads(case["packet"])
            assert hashlib.sha256(case["packet"].encode()).hexdigest() == case["packet_sha256"]
            assert packet["row"] == next(r for r in report["rows"] if r["id"] == case["id"])
            page.locator(".case-button").nth(i).click()
            assert page.locator("#caseTitle").inner_text() == case["title"]
            assert page.locator("#casePosition").inner_text() == f"Case {i+1} of 3"
            assert page.locator("#prevCase").is_disabled() == (i == 0)
            assert page.locator("#nextCase").is_disabled() == (i == 2)
            assert ("ADMITTED" if i == 0 else "WITHHELD") in page.locator("#metrics").inner_text()
            page.locator("#verify").click()
            page.wait_for_function("document.getElementById('integrity').textContent.includes('present byte commitments match')")
            assert ("5/5" if i < 2 else "1/1") in page.locator("#integrity").inner_text()
            if i == 2:
                assert "circuit bytes missing" in page.locator("#integrity").inner_text()
            with page.expect_download() as dw:
                page.locator("#download").click()
            assert dw.value.path().read_bytes() == case["packet"].encode()
            with page.expect_download() as checksum:
                page.locator("#checksum").click()
            assert checksum.value.path().read_text() == f'{case["packet_sha256"]}  e7q-{case["id"]}-historical.json\n'
            page.locator("#t-evidence").click()
            assert "Original QPY circuit commitments" in page.locator("#content").inner_text()
            if i == 2:
                assert "Not retained" in page.locator("#content").inner_text()
            page.locator("#t-checkers").click()
            if i < 2:
                page.get_by_role("button", name="Structured receipt").click()
                structured=page.locator(".facts").last.inner_text()
                assert json.loads(structured)==packet["row"]["C"]["raw"]
                page.get_by_role("button", name="Ordinary field log").click()
                items=json.loads(page.locator(".facts").last.inner_text())
                original={}
                for item in items:
                    cur=original
                    for k in item["field_path"][:-1]:
                        cur=cur.setdefault(k,{})
                    cur[item["field_path"][-1]]=item["value"]
                assert original==packet["row"]["C"]["raw"]
            page.locator("#t-limits").click()
            assert "cannot establish" in page.locator("#content").inner_text()
            page.locator("#t-pilot").click()
            assert "Production integration" in page.locator("#content").inner_text()
            page.locator("#t-overview").click()
        page.locator("#prevCase").click()
        assert page.locator("#caseTitle").inner_text() == payload["cases"][1]["title"]
        page.locator("#nextCase").click()
        assert page.locator("#caseTitle").inner_text() == payload["cases"][2]["title"]
        page.locator(".case-button").nth(1).click()
        assert "0.9023" in page.locator("#metrics").inner_text()
        assert "2.499e-33" in page.locator("#content").inner_text()
        if args.screenshots:
            args.screenshots.mkdir(parents=True,exist_ok=True)
            page.screenshot(path=str(args.screenshots/"desktop.png"),full_page=True)
        page.set_viewport_size({"width":390,"height":844})
        assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth")
        page.locator("#t-evidence").click()
        assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth")
        if args.screenshots: page.screenshot(path=str(args.screenshots/"mobile.png"),full_page=True)
        assert not errors, errors
        assert not network, network
        browser.close()
    print("PASS: reproducible build, altered input rejection, 3 exact historical rows, 3 digest checks/downloads, 2 lossless receipt comparisons, tabs, responsive layout, no page errors or network requests. No semantic execution.")


if __name__ == "__main__":
    main()
