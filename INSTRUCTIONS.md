# Instruções do Projeto

Este repositório usa UV (gerenciador de ambientes/deps), Ruff, Ty e Pytest. Desenvolva com VS Code usando as configurações em `.vscode/`.

## Setup

- Instale o UV (script oficial):

```zsh
curl -LsSf https://astral.sh/uv/install.sh | sh
export PATH="$HOME/.local/bin:$PATH"
```

- Sincronize o ambiente (dev + extras):

```zsh
uv sync --all-extras --dev
```

## Qualidade

```zsh
uv run ruff format .
uv run ruff check . --fix
uv run ty check .
uv run pytest --maxfail=1 --disable-warnings -q
```

## Tasks (taskipy)

```zsh
uv run task -l
uv run task quality
uv run task cov
uv run task app
uv run task docs-serve
```

## VS Code

- Extensões recomendadas: `.vscode/extensions.json`
- Tasks: `.vscode/tasks.json`
- Code Runner: executa Python via UV

## CI

Workflow: `.github/workflows/ci.yml` (lint, type-check, testes com cobertura)

