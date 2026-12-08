"""Strona katalogu: site/index.html z data/books.json (wdrażana na GitHub Pages)."""

from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from jinja2 import Template

from minilib.library import Library

PAGE = Template(
    """<!doctype html>
<html lang="pl"><head><meta charset="utf-8"><title>MiniLib</title>
<link rel="stylesheet"
 href="https://cdn.jsdelivr.net/npm/@picocss/pico@2/css/pico.classless.min.css">
<link rel="stylesheet"
 href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600&display=swap">
<style>
:root { --pico-font-family: Poppins, sans-serif;
  background: linear-gradient(135deg, #0b5cad, #00a3e0) fixed; }
body > main { background: var(--pico-background-color); border-radius: 1rem;
  margin-block: 2rem; padding: 2rem; box-shadow: 0 1rem 2rem #0004; }
</style></head>
<body><main>
<h1>Katalog książek MiniLib</h1>
<table>
<tr><th>Tytuł</th><th>Autor</th><th>Wolne egz.</th></tr>
{% for b in books %}<tr><td>{{ b.title }}</td><td>{{ b.author }}</td><td>{{ b.copies }}</td></tr>
{% endfor %}</table>
<p>Zaktualizowano: {{ now }}</p>
</main></body></html>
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
