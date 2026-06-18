# Agentic Learning

Agentic Learning is a standalone, agent-assisted framework for turning a deep
research report into a structured learning program: paper ingestion, study-guide
synthesis, lecture building, lecture verification, and interactive study Q&A.

The framework is intentionally independent of any single research topic. Study
workspaces are private and ignored by default so the scaffold can be published
without leaking project-specific ideas, converted papers, or lecture drafts.

## Core Workflow

```text
deep research report
  -> reference extraction and paper ingestion
  -> synthesis evidence pack
  -> study guide / reading order
  -> lecture-series scaffold
  -> one-lecture-at-a-time drafting and verification
  -> interactive study-guide Q&A and consolidation
  -> optional agent-wiki sync
```

## Quick Start

```bash
python agentic-learning/scripts/learning/al.py doctor
python agentic-learning/scripts/learning/al.py bootstrap-markitdown
python agentic-learning/scripts/learning/al.py new-study my-study --title "My Study"
```

## Documentation

The publishable documentation site lives in `docs/` and is configured for Read
the Docs with `.readthedocs.yaml`.

For copy/paste OpenCode prompts, start with
[`USER_PROMPT_GUIDE.md`](USER_PROMPT_GUIDE.md).

Local build:

```bash
python -m pip install -r docs/requirements.txt
python -m sphinx -b html docs docs/_build/html
```

Place a report at:

```text
agentic-learning/studies/my-study/sources/reports/<report>.md
```

Then in OpenCode:

```text
/al-ingest-research-sources my-study agentic-learning/studies/my-study/sources/reports/<report>.md
/al-convert-paper my-study --ref 1 --input .paper-inbox/ref_001.pdf
/al-synthesize-reading-guide my-study
/al-lecture-scaffold my-study
/al-build-lecture my-study 1
/al-verify-lecture my-study 1
/al-study-lecture my-study 1
```

## Optional Agent-Wiki Integration

Agentic Learning does not require `agent-wiki`. If a compatible `agent-wiki/`
folder is present beside this project, or if `AGENT_WIKI_ROOT` points to one,
the bridge can submit handoffs through public wiki commands.

```text
/al-wiki-sync my-study
```

If no wiki is configured, sync records are queued under
`agentic-learning/knowledge/agent_wiki_sync_queue.jsonl` and core learning
workflows still work.

## Privacy Model

- `agentic-learning/studies/*` is ignored by default.
- PDFs and transient paper inboxes are ignored by default.
- The public scaffold contains no bundled research corpus.
- Use `/al-privacy-scan` before publishing.

## MarkItDown Conversion

MarkItDown is a native Agentic Learning dependency and the default document/PDF
conversion path. The project ships with:

- `markitdown[all]` in `pyproject.toml`;
- an OpenCode MarkItDown MCP server configuration using `uvx markitdown-mcp`;
- `/al-bootstrap-markitdown` to install the local `.venv` conversion runtime;
- `/al-convert-paper` to convert and register one reference.

## Project Layout

```text
agentic-learning/
  AGENTS.md
  README.md
  docs/
  scripts/learning/al.py
  integrations/agent_wiki/
  templates/
  knowledge/
  studies/
  .opencode/agents/
  .opencode/skills/
```
