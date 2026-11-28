"""Generate the introductory chapter using only the Python standard library."""
from html import escape
from pathlib import Path

root = Path(__file__).resolve().parents[1]
source = root / "manuscripts/chapter-01.md"
title, *blocks = source.read_text(encoding="utf-8").strip().split("\n\n")
title = escape(title.removeprefix("# "))
sections = []
body = []
for block in blocks:
    content = escape(block)
    if block.startswith("## "):
        anchor = f"section-{len(sections) + 1}"
        heading = content[3:]
        sections.append(f'<li><a href="#{anchor}">{heading}</a></li>')
        body.append(f'<h2 id="{anchor}">{heading}</h2>')
    elif block.startswith("1. "):
        items = [f"<li>{line.split('. ', 1)[1]}</li>" for line in content.splitlines()]
        body.append("<ol>" + "".join(items) + "</ol>")
    elif block.startswith(r"\["):
        body.append(f'<div class="equation">{content}</div>')
    else:
        body.append(f"<p>{content}</p>")

page = f"""<!doctype html>
<html lang="ja">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}｜場の理論入門</title>
  <link rel="stylesheet" href="assets/css/style.css">
  <script defer src="https://cdn.jsdelivr.net/npm/mathjax@3.2.2/es5/tex-chtml.js"></script>
</head>
<body><main>
<nav aria-label="パンくず"><a href="index.html">場の理論入門</a> ／ 第1章</nav>
<header><h1>{title}</h1></header>
{body[0]}
<nav aria-label="章内目次"><h2>この章の内容</h2><ul>{''.join(sections)}</ul></nav>
<article>{chr(10).join(body[1:])}</article>
<footer><a href="index.html">章一覧に戻る</a></footer>
</main></body></html>
"""
(root / "docs/chapter-01.html").write_text(page, encoding="utf-8")
