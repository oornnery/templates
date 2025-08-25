# template-python

Template mínimo e produtivo para projetos Python com UV, Ruff, Ty, Pytest, VS Code e CI prontos para uso.

## Requisitos

- Python gerenciado pelo UV (o projeto já inclui `.python-version` 3.13)
- UV instalado

## Como começar

Instale as dependências:

```zsh
uv sync --all-extras --dev
```

Execute o app de exemplo:

```zsh
uv run python app/main.py
```

Saída esperada: `Hello from template-python!`

## Instalar o UV (Debian/Arch)

Método recomendado (qualquer distro):

```zsh
curl -LsSf https://astral.sh/uv/install.sh | sh
# Após instalar, garanta que ~/.local/bin esteja no PATH
export PATH="$HOME/.local/bin:$PATH"
```

Arch Linux (opcional):

```zsh
# Se disponível no seu repositório, você pode tentar:
sudo pacman -S uv
```

Observação: preferir o script oficial acima. Em distros onde o pacote não existir, use o instalador com curl.

## Qualidade de código

Formatar, lintar, type-check e testar:

```zsh
uv run ruff format .
uv run ruff check . --fix
uv run ty check .
uv run pytest --maxfail=1 --disable-warnings -q
```

Tudo de uma vez (VS Code → Terminal → Run Task): `quality: all`.

## Ferramentas globais com UV (ruff, ty, pytest)

Instalar como tool (binários gerenciados pelo UV):

```zsh
uv tool install ruff ty pytest
```

Executar sem instalar (ad-hoc) com uvx:

```zsh
uvx ruff check .
uvx ty check .
uvx pytest --maxfail=1 --disable-warnings -q
```

Dica: dentro do projeto, você também pode usar as versões fixadas via ambiente do projeto:

```zsh
uv run ruff check .
uv run ty check .
uv run pytest
```

## VS Code

- Extensões recomendadas: `.vscode/extensions.json` (o VS Code sugere instalar ao abrir).
- Code Runner executa Python via UV (configurado em `.vscode/settings.json`).
- Tasks úteis (Terminal → Run Task):
  - `uv: format`, `uv: lint`, `uv: type-check`, `uv: tests`, `quality: all`, `vscode: install extensions`.

## Tasks (taskipy)

Você pode usar as tasks definidas no `pyproject.toml` via UV:

```zsh
uv run task -l        # lista tasks
uv run task quality   # format + lint + type + test
uv run task cov       # cobertura pytest (coverage.xml)
uv run task app       # roda app exemplo
uv run task docs-serve
```

Esses aliases também estão mapeados em `.vscode/tasks.json` como `task: ...`.

## Testes

```zsh
uv run pytest --maxfail=1 --disable-warnings -q
```

## Documentação (MkDocs)

Servir localmente:

```zsh
uv run mkdocs serve -a 0.0.0.0:8001
```

## CI

GitHub Actions em `.github/workflows/ci.yml` executa lint, type-check e testes com cobertura em cada push/PR.

## Estrutura

```text
app/           # código da aplicação
testes/        # testes (pytest)
docs/          # documentação (mkdocs)
.vscode/       # configs do VS Code (settings, tasks, extensions)
pyproject.toml # metadados do projeto e deps (UV/PEP 621)
```
