"""Generate the introductory chapter using only the Python standard library."""
import argparse
import re
from html import escape
from pathlib import Path

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
selection = parser.add_mutually_exclusive_group()
selection.add_argument("--chapter", choices=["01", "02"], help="Generate a curriculum chapter")
selection.add_argument("--pilot", action="store_true", help="Generate the overview")
args = parser.parse_args()
chapter = "pilot-01" if args.pilot else f"chapter-{args.chapter or '01'}"
source = root / "manuscripts" / f"{chapter}.md"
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
    elif match := re.fullmatch(r"!\[(.*?)\]\((assets/images/[\w.-]+)\)", block):
        alt, path = match.groups()
        body.append(f'<img src="{path}" alt="{escape(alt)}" style="width:100%;max-width:32rem">')
    elif block.startswith("1. "):
        items = [f"<li>{line.split('. ', 1)[1]}</li>" for line in content.splitlines()]
        body.append("<ol>" + "".join(items) + "</ol>")
    elif block.startswith(r"\["):
        body.append(f'<div class="equation">{content}</div>')
    else:
        body.append(f"<p>{content}</p>")

links = ['<a href="index.html">章一覧に戻る</a>']
if chapter == "chapter-01":
    links.append('<a rel="next" href="chapter-02.html">次章　作用と変分原理</a>')
elif args.chapter == "02":
    links.insert(0, '<a rel="prev" href="chapter-01.html">前章　ばねから学ぶ古典力学と解析力学</a>')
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
<nav aria-label="パンくず"><a href="index.html">場の理論入門</a> ／ 第{int(args.chapter or 1)}章</nav>
<header><h1>{title}</h1></header>
{body[0]}
<nav aria-label="章内目次"><h2>この章の内容</h2><ul>{''.join(sections)}</ul></nav>
<article>{chr(10).join(body[1:])}</article>
<footer>{" ／ ".join(links)}</footer>
</main></body></html>
"""
(root / "docs" / f"{chapter}.html").write_text(page, encoding="utf-8")
