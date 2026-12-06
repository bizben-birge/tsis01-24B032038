"""Build submission/01_Report.pdf and submission/03_AI_Evidence.pdf from the Markdown and CSV sources.
The PDFs are generated, so they always say the same thing as the docs.
Usage: python tools/build_pdfs.py   (needs python-markdown and Google Chrome / Chromium)"""
import csv, html, re, subprocess, sys, pathlib, base64
import markdown

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS, OUT = ROOT / "docs", ROOT / "submission"
CHROME = "google-chrome"

CSS = """
@page { size: A4; margin: 18mm 16mm 18mm 16mm; }
body { font-family: 'DejaVu Sans', Arial, sans-serif; font-size: 10.5pt; line-height: 1.4; color: #111; }
h1 { font-size: 18pt; border-bottom: 2px solid #0f6b62; padding-bottom: 4px; margin-top: 0; page-break-before: always; }
h1.first { page-break-before: avoid; }
h2 { font-size: 13pt; color: #0f6b62; margin-top: 16px; }
h3 { font-size: 11pt; }
table { border-collapse: collapse; width: 100%; margin: 6px 0 10px; font-size: 8.6pt; }
th, td { border: 1px solid #999; padding: 3px 5px; vertical-align: top; text-align: left; overflow-wrap: break-word; }
td.short, th.short { white-space: nowrap; }
th { background: #e8f1ef; }
tr { page-break-inside: avoid; }
code { font-family: 'DejaVu Sans Mono', monospace; font-size: 8.8pt; background: #f3f3f3; }
pre { background: #f6f6f6; border: 1px solid #ddd; padding: 6px; white-space: pre-wrap; word-break: break-word; font-size: 8.2pt; }
img { max-width: 100%; }
figure { margin: 8px 0; text-align: center; page-break-inside: avoid; }
figcaption { font-size: 9pt; color: #333; }
.cover { text-align: left; }
.cover table td:first-child { width: 32%; font-weight: bold; }
.meta { color: #444; font-size: 9pt; }
"""

def nowrap_short(h):
    # keep short cells (IDs, codes, "pass") on one line so long columns do not squeeze them
    return re.sub(r"<(td|th)>([^<]{1,11})</\1>", r'<\1 class="short">\2</\1>', h)

def md(text):
    return nowrap_short(markdown.markdown(text, extensions=["tables", "fenced_code"]))

def csv_table(path):
    rows = list(csv.reader(open(path, encoding="utf-8")))
    h = "<table><tr>" + "".join(f"<th>{html.escape(c)}</th>" for c in rows[0]) + "</tr>"
    for r in rows[1:]:
        h += "<tr>" + "".join(f"<td>{html.escape(c)}</td>" for c in r) + "</tr>"
    return nowrap_short(h + "</table>")

def img(path, caption, width="100%"):
    data = base64.b64encode(pathlib.Path(path).read_bytes()).decode()
    return f'<figure><img style="max-width:{width}" src="data:image/png;base64,{data}"><figcaption>{html.escape(caption)}</figcaption></figure>'

def section(path, first=False):
    text = (DOCS / path).read_text(encoding="utf-8")
    out = md(text)
    if first:
        out = out.replace("<h1>", '<h1 class="first">', 1)
    return out

def render(html_body, pdf_path, title):
    page = f"<!DOCTYPE html><html><head><meta charset='utf-8'><title>{title}</title><style>{CSS}</style></head><body>{html_body}</body></html>"
    tmp = ROOT / "submission" / "_tmp.html"
    tmp.write_text(page, encoding="utf-8")
    subprocess.run([CHROME, "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={pdf_path}", tmp.as_uri()], check=True, capture_output=True)
    tmp.unlink()

def cover(title, extra):
    import json
    s = json.load(open(ROOT / "submission.json", encoding="utf-8"))
    rows = [("Student", s["full_name"]), ("Student ID", s["student_id"]), ("Group", s["group"]),
            ("Course", "Software Engineering (CSCI2208), KBTU, fall 2026"),
            ("Work", "Teacher Supervised Individual Study #01: Vibe-Coded Personal Website"),
            ("Website (HTTPS)", s["site_url"]), ("Repository", s["repo_url"]), ("Release tag", s["release_tag"]),
            ("Vibe-coding platform", s["vibe_platform"]), ("Vibe project", s["vibe_project_url"])] + extra
    t = "<table>" + "".join(f"<tr><td>{html.escape(a)}</td><td>{html.escape(b)}</td></tr>" for a, b in rows) + "</table>"
    return f'<div class="cover"><h1 class="first">{title}</h1>{t}</div>'

def report():
    d = DOCS / "diagrams"
    b = cover("TSIS #01 Report: Vibe-Coded Personal Website", [])
    b += md((DOCS / "report_intro.md").read_text(encoding="utf-8"))
    b += section("01_requirements.md")
    b += "<h2>requirements.csv</h2>" + csv_table(DOCS / "requirements.csv")
    b += section("02_content_privacy.md")
    b += section("03_design.md")
    b += img(d / "sitemap.png", "Figure 1. Sitemap (docs/diagrams/sitemap.mmd)", "70%")
    b += img(d / "wireframe_desktop.png", "Figure 2. Desktop wireframe")
    b += img(d / "wireframe_mobile.png", "Figure 3. Mobile wireframe (375 px)", "45%")
    b += img(d / "sequence_language_switch.png", "Figure 4. Sequence diagram: language switch (Mermaid source in docs/diagrams)")
    b += img(d / "component_diagram.png", "Figure 5. Component / class diagram (Mermaid source in docs/diagrams)", "60%")
    b += section("04_testing.md")
    b += "<h2>tests.csv (traceability: acceptance criterion to test and result)</h2>" + csv_table(DOCS / "tests.csv")
    b += section("05_ai_review.md")
    b += section("06_deployment.md")
    b += section("07_reflection.md")
    b += section("08_checkpoints.md")
    render(b, OUT / "01_Report.pdf", "01_Report")

def evidence():
    b = cover("TSIS #01 AI Evidence", [])
    b += md((DOCS / "ai_evidence_intro.md").read_text(encoding="utf-8"))
    for f in sorted((ROOT / "ai").glob("exchange-*.md")):
        text = f.read_text(encoding="utf-8")
        m = re.match(r"---\n(.*?)\n---\n", text, re.S)
        meta = dict(l.split(":", 1) for l in m.group(1).splitlines()) if m else {}
        body = text[m.end():] if m else text
        head = f"<h1>{f.stem}: {html.escape(meta.get('stage','').strip())}</h1>"
        head += "<p class='meta'>" + " | ".join(f"<b>{k.strip()}</b>: {html.escape(v.strip())}" for k, v in meta.items()) + "</p>"
        b += head + md(body.replace("\n## ", "\n### "))
    render(b, OUT / "03_AI_Evidence.pdf", "03_AI_Evidence")

if __name__ == "__main__":
    report(); evidence(); print("built", OUT / "01_Report.pdf", OUT / "03_AI_Evidence.pdf")
