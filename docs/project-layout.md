# Project Layout

A fresh checkout has two levels: the repository root and the framework folder.

```text
agentic-learning/
|-- .readthedocs.yaml
|-- AGENTS.md
|-- README.md
|-- VERSION
|-- docs/
|-- opencode.json
|-- pyproject.toml
`-- agentic-learning/
    |-- AGENTS.md
    |-- README.md
    |-- .opencode/
    |-- docs/
    |-- integrations/
    |-- knowledge/
    |-- scripts/
    |-- studies/
    `-- templates/
```

## Root Files

| File | Purpose |
|---|---|
| `.readthedocs.yaml` | Read the Docs build configuration. |
| `opencode.json` | OpenCode agents, commands, permissions, skills, and MarkItDown MCP config. |
| `pyproject.toml` | Python project metadata and MarkItDown dependency declaration. |
| `AGENTS.md` | Root agent rules and privacy expectations. |
| `.gitignore` | Keeps study workspaces, PDFs, runtime caches, and optional wiki clones out of public releases. |

## Study Workspace

Each study is private-by-default:

```text
agentic-learning/studies/<slug>/
|-- study.yaml
|-- README.md
|-- sources/
|   |-- reports/
|   |-- papers/
|   `-- lecture-series/
|-- knowledge/
`-- results/
```

| Study Path | Purpose |
|---|---|
| `study.yaml` | Study metadata and path registry. |
| `sources/reports/` | Original research report, synthesis pack, and final study guide. |
| `sources/papers/` | Converted Markdown sources and manual-download checklist. |
| `sources/lecture-series/` | Lecture folders and lecture manifest. |
| `knowledge/` | Study manifests and structured state. |
| `results/` | Optional generated outputs. |
