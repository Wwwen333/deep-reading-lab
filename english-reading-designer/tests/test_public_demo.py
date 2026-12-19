from pathlib import Path
import shutil
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
 b=p.chromium.launch(headless=True,executable_path=shutil.which("chromium"),args=["--no-sandbox"])
 page=b.new_page(viewport={"width":390,"height":844})
 page.set_default_timeout(5000)
 errors=[];page.on("pageerror",lambda e:errors.append(str(e)))
 html=(ROOT/"examples/index.html").read_text(encoding="utf-8")
 # Explicitly deny storage, exercising the in-session fallback.
 shim="<script>Object.defineProperty(window,'localStorage',{get(){throw new Error('Storage disabled in test')}});</script>"
 page.set_content(html.replace("<head>","<head>"+shim,1))
 assert page.locator(".unit-card").count()==2
 page.locator(".unit-card").first.locator("button").click()
 assert "unavailable" in page.locator("#storageStatus").inner_text()
 page.get_by_role("button",name="Mark discussed",exact=True).click()
 page.locator("#unitPicker").select_option("1")
 assert page.locator("#progress").inner_text().startswith("0 /")
 page.locator("#unitPicker").select_option("0")
 assert page.locator("#progress").inner_text().startswith("1 /")
 page.get_by_role("button",name="My Learning",exact=True).first.click()
 assert page.locator(".stat-grid .stat b").all_inner_texts()==["1/24","—","—"]
 assert "session only" in page.locator("#platform").inner_text()
 page.get_by_role("button",name="Teacher's Guide",exact=True).first.click()
 assert page.locator(".guide-step").count()==10
 assert page.evaluate("document.documentElement.scrollWidth<=window.innerWidth")
 assert not errors,errors
 print("PASS public demo, two-unit navigation, storage-denied fallback, aggregate counts, guide.")
 b.close()
