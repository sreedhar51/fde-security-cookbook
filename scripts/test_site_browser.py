"""Browser smoke/viewport regression checks against the built project subpath.

CI-only optional Playwright dependency; no real network or credentials.
Run after mkdocs build --strict. Screenshots are review-only CI artifacts.
"""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import re
import tempfile
import threading
from playwright.sync_api import sync_playwright, expect

ROOT = Path("site").resolve()
OUT = Path("site-preview")
OUT.mkdir(exist_ok=True)

class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass

def verify_layout(page):
    data = page.evaluate("""() => ({
        viewport: document.documentElement.clientWidth,
        scroll: document.documentElement.scrollWidth
    })""")
    assert data["scroll"] <= data["viewport"] + 2, data

def context(browser, width, height, base, errors):
    ctx = browser.new_context(viewport={"width": width, "height": height},
                              device_scale_factor=1, reduced_motion="reduce")
    # Do not depend on or contact external APIs, fonts or analytics.
    ctx.route("**/*", lambda route: route.continue_() if route.request.url.startswith(base)
              else route.abort())
    page = ctx.new_page()
    page.on("pageerror", lambda error: errors.append(str(error)))
    return ctx, page

def click_module(page, base, pathway, mid, anchor):
    page.goto(base + "learning/" + pathway + "/", wait_until="networkidle")
    verify_layout(page)
    content = page.locator("article.md-content__inner")
    link = content.get_by_role("link", name=re.compile(r"^" + mid + r" "))
    expect(link.first).to_be_visible()
    link.first.click()
    expect(page).to_have_url(base + "learning/materials/#" + anchor)
    heading = page.locator("h2#" + anchor)
    expect(heading).to_contain_text(mid + ":")
    expect(heading).to_be_in_viewport()
    verify_layout(page)

def main():
    assert (ROOT / "index.html").is_file()
    errors = []
    with tempfile.TemporaryDirectory() as directory:
        Path(directory, "fde-security-cookbook").symlink_to(ROOT, target_is_directory=True)
        handler = partial(QuietHandler, directory=directory)
        server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        base = f"http://127.0.0.1:{server.server_port}/fde-security-cookbook/"
        try:
            with sync_playwright() as playwright:
                browser = playwright.chromium.launch()
                ctx, page = context(browser, 1440, 1000, base, errors)
                page.goto(base, wait_until="networkidle")
                expect(page.locator("h1")).to_have_count(1)
                expect(page.locator("h1")).to_contain_text("secure enterprise AI")
                expect(page.locator(".academy-stats > div")).to_have_count(4)
                expect(page.locator(".path-card")).to_have_count(3)
                expect(page.locator(".lab-card")).to_have_count(4)
                verify_layout(page)
                page.screenshot(path=OUT / "home-desktop.png", full_page=True)
                page.locator(".experienced-card").click()
                expect(page).to_have_url(base + "learning/experienced-security/")
                verify_layout(page)
                click_module(page, base, "entry-level", "M01", "m01-engineering-foundations")
                click_module(page, base, "entry-level", "M22", "m22-portfolio-and-interview")
                click_module(page, base, "experienced-security", "M05", "m05-llms-and-inference")
                page.locator("article.md-content__inner").get_by_role("link", name="Interview questions for M05").click()
                expect(page).to_have_url(base + "learning/interviews/#llms-and-inference")
                page.locator("article.md-content__inner").get_by_role("link", name="lesson and assignment for M05").click()
                expect(page).to_have_url(base + "learning/materials/#m05-llms-and-inference")
                page.goto(base + "labs/", wait_until="networkidle")
                for lab, route in [("Lab 01", "local-ai"), ("Lab 02", "threat-model"), ("Lab 03", "policy-gateway")]:
                    page.locator("article.md-content__inner").get_by_role("link", name=re.compile("^" + lab + " ")).click()
                    expect(page).to_have_url(base + "labs/" + route + "/")
                    expect(page.locator("h1")).to_contain_text(lab)
                    verify_layout(page)
                    page.go_back(wait_until="networkidle")
                page.goto(base + "learning/security-project-portfolio/", wait_until="networkidle")
                page.locator("article.md-content__inner").get_by_role("link", name="P15 Compliance mapper").click()
                expect(page).to_have_url(base + "learning/security-project-portfolio/#p15-compliance-mapper")
                expect(page.locator("h2#p15-compliance-mapper")).to_be_in_viewport()
                page.locator("article.md-content__inner").get_by_role("link", name="A4", exact=True).first.click()
                expect(page).to_have_url(base + "learning/agent-build-track/#a4")
                expect(page.locator("a#a4")).to_have_count(1)
                page.goto(base + "labs/local-mcp-harness/", wait_until="networkidle")
                expect(page.locator("h1")).to_contain_text("Lab 07")
                expect(page.locator(".md-sidebar--primary")).to_be_visible()
                verify_layout(page)
                page.screenshot(path=OUT / "lab-desktop-light.png")
                page.locator('label[for="__palette_1"]').click()
                expect(page.locator("body")).to_have_attribute("data-md-color-scheme", "slate")
                page.screenshot(path=OUT / "lab-desktop-dark.png")
                page.goto(base, wait_until="networkidle")
                expect(page.locator("body")).to_have_attribute("data-md-color-scheme", "slate")
                verify_layout(page)
                page.screenshot(path=OUT / "home-desktop-dark.png", full_page=True)
                page.locator('label[for="__palette_0"]').click()
                expect(page.locator("body")).to_have_attribute("data-md-color-scheme", "default")
                search = page.locator(".md-search__input")
                search.click()
                search.fill("bounded harness")
                result = page.locator(".md-search-result__list a").filter(has_text="Secure local MCP").first
                expect(result).to_be_visible(timeout=15000)
                result.click()
                expect(page).to_have_url(re.compile(r"/labs/local-mcp-harness/"))
                ctx.close()
                # Phone and tablet use fresh local settings. Test both modes and mobile navigation.
                for width, height in [(390, 844), (768, 1024)]:
                    ctx, page = context(browser, width, height, base, errors)
                    page.goto(base, wait_until="networkidle")
                    verify_layout(page)
                    page.screenshot(path=OUT / f"home-{width}.png", full_page=True)
                    page.locator('label[for="__palette_1"]').click()
                    expect(page.locator("body")).to_have_attribute("data-md-color-scheme", "slate")
                    verify_layout(page)
                    page.screenshot(path=OUT / f"home-{width}-dark.png")
                    page.locator('label[for="__palette_0"]').click()
                    page.locator('label.md-header__button[for="__drawer"]').click()
                    expect(page.locator("#__drawer")).to_be_checked()
                    expect(page.locator(".md-nav--primary")).to_be_visible()
                    page.locator('label.md-overlay[for="__drawer"]').click(position={"x": width-10, "y": 60})
                    page.goto(base + "fde-role/", wait_until="networkidle")
                    expect(page.locator("h1")).to_contain_text("Forward-Deployed Engineering")
                    verify_layout(page)
                    page.screenshot(path=OUT / f"role-{width}.png")
                    click_module(page, base, "experienced-security", "M12", "m12-mcp-and-tool-governance")
                    page.screenshot(path=OUT / f"module-{width}.png")
                    click_module(page, base, "entry-level", "M07", "m07-threat-modeling")
                    page.goto(base + "learning/entry-level/", wait_until="networkidle")
                    page.locator("article.md-content__inner").get_by_role("link", name="Lab 02", exact=True).click()
                    expect(page).to_have_url(base + "labs/threat-model/")
                    verify_layout(page)
                    page.goto(base + "labs/local-mcp-harness/", wait_until="networkidle")
                    verify_layout(page)
                    ctx.close()
                browser.close()
            assert not errors, errors
            print("Browser checks passed: project base path, desktop/tablet/phone widths, "
                  "homepage links, weekly module deep links, lesson/interview round trip, portfolio and lab navigation, local search, persisted palette and mobile drawer.")
        finally:
            server.shutdown()
            server.server_close()
            thread.join()

if __name__ == "__main__":
    main()
