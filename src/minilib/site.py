"""Strona katalogu: site/index.html z data/books.json (wdrażana na GitHub Pages)."""

from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from jinja2 import Template

from minilib.library import Library

PAGE = Template(
    """<!doctype html>
<html lang="pl"><head><meta charset="utf-8"><title>MiniLib</title></head>
<body>
<h1>Katalog książek MiniLib</h1>
<table>
<tr><th>Tytuł</th><th>Autor</th><th>Wolne egz.</th></tr>
{% for b in books %}<tr><td>{{ b.title }}</td><td>{{ b.author }}</td><td>{{ b.copies }}</td></tr>
{% endfor %}</table>
<p>Zaktualizowano: {{ now }}</p>
</body></html>
""",
    autoescape=True,
)


def build(out: str = "site/index.html", books: str = "data/books.json") -> None:
    library = Library.from_file(books)
    html = PAGE.render(
        books=sorted(library.books, key=lambda b: b.title),
        now=f"{datetime.now(ZoneInfo('Europe/Warsaw')):%Y-%m-%d %H:%M}",
    )
    Path(out).parent.mkdir(exist_ok=True)
    Path(out).write_text(html, encoding="utf-8")


if __name__ == "__main__":
    build()
