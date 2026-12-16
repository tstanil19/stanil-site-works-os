"""Optional browser regression check. Run from the repository root."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import json

with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path='/usr/bin/chromium')
    page = browser.new_page()
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.set_content(Path("plan.html").read_text())
    def result():
        return page.evaluate("forecast(read())")
    sample = result()
    assert sample["recorded"] == 24_000
    assert sample["total"] == 33_000
    assert sample["signups"] == 50
    assert sample["rows"][-1]["cash"] == -100
    for width in [375, 1280]:
        page.set_viewport_size({"width": width, "height": 900})
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    page.fill("#s0_4", "600")
    assert result()["recorded"] == 24_300 and result()["peak"] == 1
    page.select_option("#closed", "1")
    assert result()["earned"] == 2250 and result()["stale"] == 3000
    page.fill("#win", "0")
    assert result()["extra"] is None
    page.fill("#conversion", "0")
    assert result()["signups"] is None
    page.fill("#output", "0")
    assert page.is_disabled("#save") and page.is_hidden("#results")
    page.fill("#output", "250")
    with page.expect_download() as download:
        page.click("#save")
    path = download.value.path()
    page.select_option("#closed", "12")
    assert result()["total"] == 24_300 and result()["peak"] == 0
    page.on("dialog", lambda dialog: dialog.accept())
    page.set_input_files("#file", str(path))
    page.wait_for_function("document.querySelector('#closed').value==='1'")
    invalid = json.loads(path.read_text())
    invalid['values'].update(target=1, closed=13)
    page.set_input_files("#file", {"name":"bad.json","mimeType":"application/json",
                                   "buffer":json.dumps(invalid).encode()})
    page.wait_for_function("!document.querySelector('#file').value")
    assert page.input_value("#target") == "30000"
    page.click("#clear")
    assert result()["recorded"] == result()["total"] == result()["peak"] == 0
    page.fill("#win", "25")
    assert result()["extra"] == 120_000
    assert not errors, errors
    browser.close()
    print("Planning checks passed")
