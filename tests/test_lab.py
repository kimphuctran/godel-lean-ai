"""Browser checks for the companion lab. Install playwright and use Chromium.
Run: python tests/test_lab.py [path-to-chromium]
"""
from pathlib import Path
import sys
from itertools import product
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=sys.argv[1] if len(sys.argv)>1 else None,args=["--no-sandbox"])
    page = browser.new_page(viewport={"width":1280,"height":920})
    errors=[]
    page.on("pageerror",lambda e: errors.append(str(e)))
    page.goto((root/"index.html").as_uri())
    assert page.locator("#encoded").inner_text()=="15750"
    page.locator("button[data-expr='x0 = x0']").click()
    assert page.locator("#encoded").inner_text()=="9000000000000000"
    page.locator("#sub").click()
    assert page.locator("#encoded").inner_text()=="2630733585480"
    page.locator("#decode").click()
    assert "S S 0 = S S 0" in page.locator("#decoded").inner_text()
    for val in ("1","6","4","0","123abc","97","10"):
        page.locator("#decodeInput").fill(val)
        page.locator("#decode").click()
        # 6 has exponents 1,1 and is a valid two-token sequence, though not a formula.
        assert ("Decoded tokens" in page.locator("#decoded").inner_text()) == (val=="6" or val=="4")
    # Exhaustive short sequences in the same alphabet, with exact BigInt arithmetic.
    assert page.evaluate("""() => {let n=0; for(let a of Object.keys(alphabet))for(let b of Object.keys(alphabet))for(let c of Object.keys(alphabet)){let xs=[a,b,c];if(decode(String(encode(xs))).join(' ')!==xs.join(' '))throw Error('round trip'); n++;} return n}""")==17**3
    page.locator("[data-tab=lean]").click()
    page.locator("#leanChoices button").filter(has_text="type error").click()
    assert "  hP\n" in page.locator("#leanSource").input_value()
    page.locator("#leanSource").fill("theorem test : True := by trivial")
    assert page.evaluate("decodeURIComponent(document.querySelector('#openLean').hash.slice(6))")=="theorem test : True := by trivial"
    page.locator("#resetLean").click()
    assert "  hP\n" in page.locator("#leanSource").input_value()
    page.locator("[data-tab=ai]").click()
    assert page.locator("#coverageFrac").inner_text()=="4/6"
    assert page.locator("#accuracyFrac").inner_text()=="4/4"
    assert page.locator("#boundAcc").inner_text()=="5/6"
    page.locator("#majority").click()
    assert page.locator("#accuracyFrac").inner_text()=="5/6"
    assert page.locator("#errors").inner_text()=="1"
    page.locator("#deferAll").click()
    assert page.locator("#accuracy").inner_text()=="—"
    page.locator("#refine").check()
    page.locator("#safe").click()
    assert page.locator("#accuracyFrac").inner_text()=="6/6"
    assert page.locator("#ruleCount").inner_text()=="81"
    # Check every deterministic policy in both observation partitions.
    report=page.evaluate("""() => {const result=[];for(const fresh of [false,true]){refined=fresh;const keys=Object.keys(groupStates());let max=0,safe=0,count=0;function recurse(i){if(i<keys.length){for(const x of [-1,0,1]){actions[keys[i]]=x;recurse(i+1)}return;}count++;let answered=0,correct=0;for(let s of states){const a=actions[observation(s)];if(a!==-1){answered++;correct+=Number(a===s[2])}}if(answered===6)max=Math.max(max,correct);if(answered===correct)safe=Math.max(safe,answered);}recurse(0);result.push([count,max,safe])}return result}""")
    assert report==[[27,5,4],[81,6,6]],report
    page.locator("#refine").uncheck()
    page.locator("#safe").click()
    assert page.locator("#bestCost").inner_text()=="0.1667"
    assert page.locator("#queryCov").inner_text()=="93.33%"
    for lang in ("fr","nl","vi","en"):
        page.locator("#lang").select_option(lang)
        assert page.locator("html").get_attribute("lang")==lang
        for tab in ("godel","lean","ai"):
            page.locator(f"[data-tab={tab}]").click()
            assert page.locator(f"#{tab}").is_visible()
            assert page.evaluate("Array.from(document.querySelectorAll('[data-t]')).every(e=>e.textContent===t(e.dataset.t))")
            for width in (390,1280):
                page.set_viewport_size({"width":width,"height":900})
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth+1"),(lang,tab,width)
    assert not errors,errors
    print("PASS 4,913 encoding round trips; 108 policies; 4 languages × 3 tabs × 2 viewports; Lean URL and example reset")
    browser.close()
