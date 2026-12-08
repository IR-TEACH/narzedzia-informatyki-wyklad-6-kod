from minilib.site import build


def test_page_lists_every_book(tmp_path):
    out = tmp_path / "index.html"

    build(str(out))

    html = out.read_text(encoding="utf-8")
    assert "Katalog książek MiniLib" in html
    assert "Clean Code" in html
    assert "The Cuckoo&#39;s Egg" in html  # apostrof jako encja HTML
