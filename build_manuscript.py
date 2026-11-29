from pathlib import Path

import markdown
from playwright.sync_api import sync_playwright


ROOT = Path(__file__).resolve().parent
REPORT_DIR = ROOT / "results" / "phase5"
MARKDOWN_PATH = REPORT_DIR / "FINAL_RESEARCH_REPORT.md"
HTML_PATH = REPORT_DIR / "FINAL_RESEARCH_REPORT.html"
PDF_PATH = REPORT_DIR / "FINAL_RESEARCH_REPORT.pdf"
CSS_PATH = REPORT_DIR / "manuscript_style.css"


def build_html() -> None:
    body = markdown.markdown(
        MARKDOWN_PATH.read_text(encoding="utf-8"),
        extensions=["tables", "fenced_code", "sane_lists"],
    )
    css = CSS_PATH.read_text(encoding="utf-8")
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>How Much Biological Detail Does a Neuron Model Need?</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">
<style>{css}</style>
</head>
<body>
<main class="manuscript-body">{body}</main>
<script src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"></script>
<script>
renderMathInElement(document.body, {{
  delimiters: [
    {{left: "$$", right: "$$", display: true}},
    {{left: "$", right: "$", display: false}}
  ]
}});
</script>
</body>
</html>
"""
    HTML_PATH.write_text(html, encoding="utf-8")


def build_pdf() -> None:
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(HTML_PATH.as_uri(), wait_until="networkidle")
        page.emulate_media(media="screen")
        page.pdf(
            path=str(PDF_PATH),
            format="A4",
            print_background=True,
            prefer_css_page_size=True,
        )
        browser.close()


if __name__ == "__main__":
    build_html()
    build_pdf()
    print(f"Built {HTML_PATH}")
    print(f"Built {PDF_PATH}")
