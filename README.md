# MiniLib

Mała biblioteka MiniLib: katalog książek, czytelnicy, przypomnienia o zwrocie.

Uruchomienie:

```
uv run minilib                              # katalog książek
uv run python -m minilib.notify             # przypomnienie SMS
uv run uvicorn minilib.api:app --reload     # API: http://127.0.0.1:8000/docs
uv run python -m minilib.site               # strona katalogu: site/index.html
```

Tokeny testowe API: `token-anna`, `token-jan`.

Jakość kodu:

```
uv run ruff check                                   # linter
uv run pytest --cov=minilib --cov-branch --cov-report=term-missing
uv run mypy src                                     # typy
uv run pre-commit install                           # bramka przed każdym commitem
```

CI/CD: `.github/workflows/ci.yml`. Każdy push i PR: Ruff, mypy, pytest. Push na `main`: strona katalogu na GitHub Pages.
W swoim forku: zakładka Actions → włącz workflowy; Settings → Pages → Source: GitHub Actions.

