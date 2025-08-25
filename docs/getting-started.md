# Getting started

## Requisitos

- Python 3.13 (gerenciado pelo UV)
- UV instalado

## Instalação

```bash
uv sync
```

## Qualidade

```bash
uv run ruff format .
uv run ruff check . --fix
uv run ty check .
uv run pytest
```
