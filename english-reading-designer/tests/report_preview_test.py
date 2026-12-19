from pathlib import Path
from playwright.sync_api import sync_playwright
import shutil, sys
import fitz
html=Path(sys.argv[1]).read_text(encoding="utf-8")
folder=Path(sys.argv[2])
with sync_playwright() as pw:
 b=pw.chromium.launch(headless=True,executable_path=shutil.which("chromium"),args=["--no-sandbox"])
 page=b.new_page(viewport={"width":1440,"height":900})
 errors=[];page.on("pageerror",lambda e:errors.append(str(e)))
 page.set_default_timeout(5000)
 page.set_content(html)
 def btn(n):return page.get_by_role("button",name=n,exact=True)
 # Populate one objective response and one draft in U1.
 page.locator(".unit-card").first.locator("button").click()
 btn("Mark discussed").click()
 page.locator("#steps button").nth(1).click()
 page.locator(".option").first.click();btn("Check answer").click()
 page.locator("#steps button").nth(3).click()
 page.get_by_role("textbox",name="Your response").fill("We can learn from one another. Let us keep trying.")
 btn("Save response").click()
 page.locator("#steps button").nth(4).click()
 btn("Print / Save PDF").click()
 assert page.locator("#reportView").is_visible()
 assert page.locator("#reportBody h1").inner_text()=="Unit Learning Report"
 assert page.locator(".report-unit").count()==1
 assert "We can learn from one another." in page.locator("#reportBody").inner_text()
 assert page.locator("#reportBody .stat-grid .stat b").first.inner_text()=="3/20"
 # Check print button calls native print (without opening blocking dialog).
 page.evaluate("window.__printCalls=0; window.print=()=>window.__printCalls++")
 page.locator("#printReport").click()
 print("Print callback",page.evaluate("window.__printCalls"),flush=True)
 assert page.evaluate("window.__printCalls")>=1
 page.pdf(path=str(folder/"unit.pdf"),prefer_css_page_size=True,print_background=True)
 text="".join(p.get_text() for p in fitz.open(folder/"unit.pdf"))
 assert "Unit Learning Report" in text and "3/20" in text and "Back to learning" not in text
 btn("← Back to learning").click()
 assert page.locator("#sectiontitle").inner_text()=="Review"
 btn("My Learning").first.click()
 btn("Print / Save PDF").click()
 assert page.locator(".report-unit").count()==4
 assert page.locator("#reportBody .stat-grid .stat b").first.inner_text()=="3/77"
 page.pdf(path=str(folder/"all.pdf"),prefer_css_page_size=True,print_background=True)
 doc=fitz.open(folder/"all.pdf")
 text="".join(p.get_text() for p in doc)
 assert "Learning Report" in text and "3/77" in text and "Unit 4" in text
 assert "Choose “Save as PDF”" not in text and "Back to learning" not in text
 page.set_viewport_size({"width":390,"height":844})
 assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
 btn("← Back to learning").click()
 assert page.locator("#platform").is_visible()
 assert not errors,errors
 print("PASS unit report, four-unit report, correct totals, written response, native print handler, actual A4 PDF render and text extraction, mobile width, return navigation; no JS errors.")
 print("PDF pages:",len(fitz.open(folder/"unit.pdf")),len(doc))
 b.close()
