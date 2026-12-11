#!/usr/bin/env python3
"""Renderiza README.md a un preview HTML con el aspecto real de GitHub (dark).

Uso:  uv run --with markdown python tools/build_preview.py
Genera preview.html en la raíz del repo.
"""
import pathlib
import markdown

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "README.md"
OUT = ROOT / "preview.html"

body = markdown.markdown(
    SRC.read_text(encoding="utf-8"),
    extensions=["tables", "fenced_code", "md_in_html", "sane_lists"],
)

# El banner animado se captura a medio frame en un screenshot headless; para el
# preview se usa el frame estático equivalente (mismo generador).
body = body.replace('src="assets/hero.svg"', 'src="assets/hero-frame.svg"')

TEMPLATE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<title>preview — github.com/pequepadawans</title>
<style>
  :root {{ color-scheme: dark; }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0; background: #0d1117; color: #e6edf3;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Noto Sans", Helvetica, Arial, sans-serif;
    -webkit-font-smoothing: antialiased;
  }}
  .mockbar {{
    background: #161b22; border-bottom: 1px solid #30363d; color: #7d8590;
    font: 11px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
    padding: 6px 16px; letter-spacing: .06em;
  }}
  .repo {{ max-width: 1012px; margin: 0 auto; padding: 24px 32px 0; }}
  .crumbs {{ display: flex; align-items: center; gap: 8px; font-size: 20px; }}
  .crumbs a {{ color: #4493f8; text-decoration: none; }}
  .crumbs b {{ color: #e6edf3; font-weight: 600; }}
  .badge {{
    font-size: 12px; font-weight: 500; color: #7d8590; border: 1px solid #30363d;
    border-radius: 2em; padding: 0 7px; margin-left: 8px; line-height: 18px;
  }}
  .tabs {{ margin-top: 20px; border-bottom: 1px solid #30363d; display: flex; }}
  .tab {{
    display: flex; align-items: center; gap: 8px; padding: 8px 16px;
    font-size: 14px; color: #e6edf3; border: 1px solid transparent;
    border-bottom: 0; border-radius: 6px 6px 0 0; background: #0d1117;
    position: relative; top: 1px;
  }}
  .tab.active {{ border-color: #30363d; font-weight: 600; }}
  .content {{ max-width: 1012px; margin: 0 auto; padding: 24px 32px 60px; }}

  .markdown-body {{ font-size: 16px; line-height: 1.5; word-wrap: break-word; }}
  .markdown-body p {{ margin: 0 0 16px; }}
  .markdown-body h2 {{
    font-size: 1.5em; font-weight: 600; margin: 24px 0 16px;
    padding-bottom: .3em; border-bottom: 1px solid #30363d; line-height: 1.25;
  }}
  .markdown-body ul {{ margin: 0 0 16px; padding-left: 2em; }}
  .markdown-body li {{ margin: .25em 0; }}
  .markdown-body a {{ color: #4493f8; text-decoration: none; }}
  .markdown-body a:hover {{ text-decoration: underline; }}
  .markdown-body code {{
    font-family: ui-monospace, SFMono-Regular, "SF Mono", Menlo, Consolas, "Liberation Mono", monospace;
    font-size: 85%; padding: .2em .4em; border-radius: 6px;
    background: rgba(110,118,129,.4);
  }}
  .markdown-body table {{ border-collapse: collapse; margin: 0 0 16px; }}
  .markdown-body th, .markdown-body td {{ padding: 6px 13px; border: 1px solid #30363d; }}
  .markdown-body th {{ font-weight: 600; background: #161b22; }}
  .markdown-body tr:nth-child(2n) {{ background: #161b22; }}
  .markdown-body hr {{ height: .25em; padding: 0; margin: 24px 0; background: #30363d; border: 0; }}
  .markdown-body img {{ max-width: 100%; }}
  .markdown-body sub {{ font-size: 12px; }}
  /* GitHub alinea con align=center en el <p> */
  .markdown-body p[align="center"] {{ text-align: center; }}
</style></head>
<body>
  <div class="mockbar">local preview · github.com/pequepadawans (dark)</div>
  <div class="repo">
    <div class="crumbs">
      <svg height="16" viewBox="0 0 16 16" width="16" fill="#7d8590" aria-hidden="true"><path d="M2 2.5A2.5 2.5 0 0 1 4.5 0h8.75a.75.75 0 0 1 .75.75v12.5a.75.75 0 0 1-.75.75h-2.5a.75.75 0 0 1 0-1.5h1.75v-2h-8a1 1 0 0 0-.714 1.7.75.75 0 1 1-1.072 1.05A2.495 2.495 0 0 1 2 11.5Zm10.5-1h-8a1 1 0 0 0-1 1v6.708A2.486 2.486 0 0 1 4.5 9h8ZM5 12.25a.25.25 0 0 1 .25-.25h3.5a.25.25 0 0 1 .25.25v3.25a.25.25 0 0 1-.4.2l-1.45-1.087a.249.249 0 0 0-.3 0L5.4 15.7a.25.25 0 0 1-.4-.2Z"/></svg>
      <a href="https://github.com/pequepadawans">pequepadawans</a>
      <span style="color:#7d8590">/</span>
      <b>pequepadawans</b>
      <span class="badge">Public</span>
    </div>
    <div class="tabs">
      <div class="tab active">
        <svg height="16" viewBox="0 0 16 16" width="16" fill="#7d8590" aria-hidden="true"><path d="M0 1.75A.75.75 0 0 1 .75 1h4.253c.023 0 .044.006.062.017a.75.75 0 0 1 .123.058l1.226.612a.75.75 0 0 0 .335.079h8.5a.75.75 0 0 1 .75.75v10.75a.75.75 0 0 1-.75.75H.75a.75.75 0 0 1-.75-.75Z"/></svg>
        README.md
      </div>
    </div>
  </div>
  <div class="content">
    <article class="markdown-body">
{body}
    </article>
  </div>
</body></html>
"""

OUT.write_text(TEMPLATE.format(body=body), encoding="utf-8")
print(f"escrito {OUT}")
