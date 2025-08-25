# AGENT.md

This file provides guidance for LLM agents and developers working with this repository using **Python** and **Astral-sh** tools (`uv`/`uvx`, `ruff`, `ty`).  
**Follow all instructions, keep the project consistent, and automate wherever possible.**

***

## 1. Purpose and Scope

- **Goal:** Automate, maintain, and ensure code quality, consistency, and robust CI/CD for this repository.
- **Allowed to edit:** `src/`, `app/`, `tests/`, docs (`/docs/`), config, workflows.
- **Restricted:** System-wide files, package manager meta outside scope, DB migrations unless instructed.

***

## 2. Project Structure and Developer Workflow

**Project layout:**

```bash
tree -a -I '.venv|.git'
.
|-- .env.example # Sample environment variables
|-- .gitignore # Git ignore file
|-- .python-version # Python version management
|-- .vscode # VSCode settings
|   `-- settings.json
|-- AGENT.md # Guidance for agents and developers
|-- CHANGELOG.md # Versioned changelog
|-- INSTRUCTIONS.md # System/project architecture, high-level dev notes
|-- README.md # Entry readme, usage info
|-- TODO.md # Task and story tracking
|-- app # Core source code or `app/`
|   `-- __init__.py
|   `-- main.py
|-- docs # Documentation for contributors and API docs
|-- pyproject.toml # Project metadata, dependencies (PEP 621)
|-- testes # Test files
`-- uv.lock

5 directories, 14 files
```

**Daily Development Workflow:**

1. **Check out tasks** in `TODO.md`
2. **Pull** main branch and ensure your branch is up to date.
3. **Write/Refactor/Implement** code in `src/` or `app/`
4. **Write/Update tests** in `tests/`
5. **Automate pre-commit** (format, lint, type-check) before every push:
   - `uv run ruff format .`
   - `uv run ruff check . --fix`
   - `uv run ty check .`
6. **Run all tests**: `uv run pytest`
   - **Test coverage**: `uv run pytest --cov=yourproject`
7. **Update** `TODO.md`, `CHANGELOG.md`, and documentation as needed.
8. **Push** changes to your branch/repository.
9. **Commit message**: Should reflect the main change/task (see Conventional Commits if using them).
10. **CI/CD will verify** using GitHub Actions on push/PR.
11. **Keep update files** `README.md`, `TODO.md`, `CHANGELOG.md`, `INSTRUCTIONS.md` and `/docs` current.

***

## 3. Task Templates and Automation Best Practices

- **Add dev dependency and sync:**  
  `uv add --dev <package> && uv sync`
- **Refactor for style:**  
  `uv run ruff check <file> --fix`
- **Write or update unit tests:**  
  Place in `tests/`; cover all new/changed code.
- **Rollback on sync failure:**  
  If `uv sync` fails, restore previous lockfile.
- **Emit logs:**  
  Every automation/apply step should log to `automation.log`:

  ```json
  {
    "action": "lint",
    "result": "passed",
    "affectedFiles": ["src/main.py"]
  }
  ```

- **CI/CD mapping:**  
  Check the `.github/workflows/ci.yml` and `.github/workflows/release.yml`.
- **Confirm before destructive change:**  
  Prompt before uninstall/down-migration/removal.
- **Support dry-run**:  
  Use `--dry-run` where supported.

***

## 4. Environment, Dependency, and Tooling Automation

### UV (core workflow)

- **uv help:** `uv --help`
- **init project:** `uv init`
- **add package:** `uv add <package>`
- **remove package:** `uv remove <package>`
- **sync packages:** `uv sync`
- **show tree:** `uv tree`
- **run script:** `uv run <command>`
- **clean cache:** `uv cache clean`
- **pin Python version:**  
  - Create `.python-version` (`uv python pin 3.11.9`)
  - Install: `uv python install` (uses `.python-version`)
  - Used automatically by UV tools

### Code Quality

- **Ruff linter/formatter:**  
  `uv run ruff check .`  
  `uv run ruff format .`
- **Ty type checker:**  
  `uv run ty check .`

***

## 5. Configuration Examples

### VSCode `settings.json`

```json
{
  "python.defaultInterpreterPath": "${workspaceFolder}/.venv/bin/python",
  "python.venvPath": "${workspaceFolder}/.venv",
  "python.linting.enabled": true,
  "python.linting.ruffEnabled": true,
  "python.linting.flake8Enabled": false,
  "editor.formatOnSave": true,
  "editor.codeActionsOnSave": {
    "source.organizeImports": true,
    "source.fixAll.ruff": true
  },
  "python.analysis.typeCheckingMode": "basic",
  "python.analysis.extraPaths": ["src", "app"],
  "python.testing.provider": "pytest",
  "python.testing.pytestArgs": ["tests"],
  "git.enableCommitSigning": true,
  "files.exclude": {
    "**/__pycache__": true,
    "**/*.pyc": true,
    ".venv": true,
    "dist": true,
    "build": true
  }
}
```

### Python `pyproject.toml` (UV/PEP 621)

```toml
[project]
name = "your-project"
version = "0.1.0"
description = "A brief description of your project"
readme = "README.md"
requires-python = ">=3.11"
authors = [
  { name = "Your Name", email = "you@example.com" }
]

# Runtime dependencies (add with: `uv add <pkg>`)
dependencies = []

[dependency-groups]
dev = [
  "ruff>=0.5.0",
  "ty>=0.9.0",
  "pytest>=8.0.0",
  "pytest-asyncio>=0.23.0"
]

[tool.ruff]
line-length = 88
select = ["E", "F", "U", "C"]
ignore = ["E203", "W503"]

[tool.ty]
ignore = []
warnings = ["unused-ignore", "undefined-name"]

[tool.pytest.ini_options]
minversion = "6.0"
addopts = "--strict-markers --tb=short"
testpaths = ["tests"]

[build-system]
requires = ["hatchling>=1.18"]
build-backend = "hatchling.build"
```

### Neovim `init.lua`

```lua
vim.opt.termguicolors = true
vim.opt.number = true
vim.opt.relativenumber = true
vim.opt.signcolumn = "yes"
vim.opt.expandtab = true
vim.opt.shiftwidth = 4
vim.opt.tabstop = 4

require("lspconfig").pyright.setup{}
local cmp = require("cmp")
cmp.setup({
  snippet = { expand = function(args) vim.fn["vsnip#anonymous"](args.body) end },
  mapping = cmp.mapping.preset.insert({
    ["<C-Space>"] = cmp.mapping.complete(),
    ["<CR>"]     = cmp.mapping.confirm({ select = true }),
  }),
  sources = cmp.config.sources({
    { name = "nvim_lsp" },
    { name = "path" },
  })
})

local null_ls = require("null-ls")
null_ls.setup({
  sources = {
    null_ls.builtins.formatting.ruff,
    null_ls.builtins.diagnostics.ruff,
    null_ls.builtins.formatting.black,
  },
})
null_ls.register(null_ls.builtins.diagnostics.ty)
require("nvim-treesitter.configs").setup({
  ensure_installed = {"python", "lua"},
  highlight = { enable = true }
})
require("telescope").setup{}
vim.keymap.set("n", "<leader>ff", require("telescope.builtin").find_files)
require("mason").setup()
require("mason-lspconfig").setup()
vim.keymap.set("n", "<leader>t", ":!uv run pytest %<CR>", { noremap = true, silent = true })
```

***

## 6. Containerization and Environment Variables

### Dockerfile (UV best practice, single stage)

```Dockerfile
FROM ghcr.io/astral-sh/uv:python3.11-bookworm-slim
WORKDIR /app

COPY pyproject.toml uv.lock ./
COPY .python-version ./.python-version
RUN --mount=type=cache,target=/root/.cache/uv \
  if [ -f .python-version ]; then uv python install; fi
RUN --mount=type=cache,target=/root/.cache/uv \
  uv sync --frozen --no-dev

COPY . .

# Uncomment below for quality gates (for dev or CI builds)
# RUN --mount=type=cache,target=/root/.cache/uv uv sync --frozen --all-extras --dev
# RUN uv run ruff check . && uv run ty check . && uv run pytest --maxfail=1 --disable-warnings -q

CMD ["uv", "run", "python", "main.py"]
```

### docker-compose.yml (production)

```yaml
version: "3.9"
services:
  app:
    build:
      context: .
      dockerfile: Dockerfile
    image: your-project:latest
    container_name: your-project
    ports:
      - "${PORT:-8000}:8000"
    env_file:
      - .env
    depends_on:
      - db
  db:
    image: postgres:15
    container_name: your-project-db
    env_file:
      - .env
    volumes:
      - db-data:/var/lib/postgresql/data
volumes:
  db-data:
```

### docker-compose-dev.yml (development)

```yaml
version: "3.9"
services:
  app:
    build:
      context: .
      dockerfile: Dockerfile
    volumes:
      - .:/app
      # - ~/.cache/uv:/root/.cache/uv # Optional UV cache
    ports:
      - "${PORT:-8000}:8000"
    env_file:
      - .env
    command: uv run uvicorn main:app --reload --host 0.0.0.0 --port 8000
    depends_on:
      - db
  db:
    image: postgres:15
    env_file:
      - .env
    volumes:
      - db-data:/var/lib/postgresql/data
volumes:
  db-data:
```

### Environment Variables

- Template: `.env.example`  
  (never commit actual secret `.env`)

```env
UV_ENV=development
PORT=8000
DATABASE_URL=postgresql://user:pass@localhost:5432/dbname
# For docker-compose: DATABASE_URL=postgresql://user:pass@db:5432/dbname
```

***

## 7. CI/CD

### .github/workflows/ci.yml

```yaml
name: CI
on:
  push:
    branches: [ main, master ]
  pull_request:
    branches: [ main, master ]
jobs:
  build-and-test:
    runs-on: ubuntu-latest
    services:
      postgres:
        image: postgres:15
        env:
          POSTGRES_USER: user
          POSTGRES_PASSWORD: pass
          POSTGRES_DB: dbname
        ports:
          - 5432:5432
        options: >-
          --health-cmd "pg_isready -U user -d dbname"
          --health-interval 10s
          --health-timeout 5s
          --health-retries 5
    steps:
      - uses: actions/checkout@v3
      - name: Set up UV
        uses: astral-sh/setup-uv@v4
      - name: Read .python-version
        id: pyver
        run: echo "version=$(cat .python-version 2>/dev/null || echo 3.11)" >> "$GITHUB_OUTPUT"
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "${{ steps.pyver.outputs.version }}"
      - name: Sync dependencies (locked)
        run: uv sync --frozen
      - name: Lint with Ruff
        run: uv run ruff check .
      - name: Type check with ty
        run: uv run ty check .
      - name: Run tests
        run: uv run pytest --maxfail=1 --disable-warnings -q
      - name: Upload coverage
        uses: codecov/codecov-action@v4
        with:
          files: coverage.xml
```

### .github/workflows/release.yml

```yaml
name: Release
on:
  push:
    tags:
      - 'v*.*.*'
jobs:
  publish:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Set up UV
        uses: astral-sh/setup-uv@v4
      - name: Read .python-version
        id: pyver
        run: echo "version=$(cat .python-version 2>/dev/null || echo 3.11)" >> "$GITHUB_OUTPUT"
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "${{ steps.pyver.outputs.version }}"
      - name: Build sdist/wheel
        run: uv build
      - name: Publish to PyPI
        env:
          UV_PUBLISH_TOKEN: ${{ secrets.PYPI_TOKEN }}
        run: uv publish --token "$UV_PUBLISH_TOKEN"
```

***

## 8. Docs Automation: MkDocs

### Install dev dependencies

```shell
uv add --dev mkdocs mkdocs-material mkdocstrings[python] mkdocs-autorefs mkdocs-literate-nav mkdocs-section-index mkdocs-gen-files
uv add --dev pymdown-extensions  # for better markdown
```

### Structure

```bash
docs/
  index.md
  getting-started.md
  api/
    index.md
mkdocs.yml
```

### Minimal `mkdocs.yml`

```yaml
site_name: Your Project Docs
site_url: https://<your-user>.github.io/<your-repo>/
repo_url: https://github.com/<your-user>/<your-repo>
theme:
  name: material
  language: en
nav:
  - Home: index.md
  - Getting started: getting-started.md
  - API: api/index.md
plugins:
  - search
  - autorefs
  - mkdocstrings:
      default_handler: python
      handlers:
        python:
          options:
            docstring_style: google
            show_source: true
  - gen-files
  - literate-nav
  - section-index
markdown_extensions:
  - admonition
  - toc:
      permalink: true
  - pymdownx.highlight
  - pymdownx.superfences
watch:
  - src
  - app
```

### Commands

- Run docs locally: `uv run mkdocs serve -a 0.0.0.0:8001`
- Build static site: `uv run mkdocs build --clean --site-dir site`
- Deploy: `uv run mkdocs gh-deploy --force`

### GitHub Actions example (`docs.yml`)

```yaml
name: Docs
on:
  push:
    branches: [ main, master ]
  workflow_dispatch:
permissions:
  contents: read
  pages: write
  id-token: write
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Set up UV
        uses: astral-sh/setup-uv@v4
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      - name: Sync dev dependencies
        run: uv sync --all-extras --dev --frozen
      - name: Build MkDocs
        run: uv run mkdocs build --strict --clean --site-dir site
      - name: Upload Pages artifact
        uses: actions/upload-pages-artifact@v3
        with:
          path: site
  deploy:
    needs: build
    runs-on: ubuntu-latest
    environment:
      name: github-pages
      url: ${{ steps.deployment.outputs.page_url }}
    steps:
      - name: Deploy to GitHub Pages
        id: deployment
        uses: actions/deploy-pages@v4
```

- Enable GitHub Pages (source: GitHub Actions).

***

## 9. References

- [uv documentation](https://docs.astral.sh/uv/)
- [Ruff tutorial](https://docs.astral.sh/ruff/tutorial/)
- [ty: Getting Started](https://docs.astral.sh/ty/)
- [MkDocs](https://www.mkdocs.org/)
- [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/)
- [mkdocstrings (Python)](https://mkdocstrings.github.io/python/)

***

**Keep `README.md`, `TODO.md`, `CHANGELOG.md`, `INSTRUCTIONS.md` and `/docs` current.
Never add a package by editing the `pyproject.toml` file, e.g., `fastapi>=0.116.1`. Always use `uv add <package>`.
Update templates, configs, and CI as new tools or conventions emerge.  
Automation and clarity are paramount!**
