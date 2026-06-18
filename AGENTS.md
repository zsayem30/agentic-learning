# Agentic Learning Agent Rules

This repository is the standalone Agentic Learning scaffold. It helps agents and
users convert research reports into source-grounded learning artifacts.

## Boundaries

- The framework is topic-neutral. Do not add private research corpora to the
  public scaffold.
- Study workspaces live under `agentic-learning/studies/<study-slug>/` and are
  ignored by default.
- Converted papers, PDFs, lecture drafts, and learner Q&A are study artifacts,
  not framework code.
- `agent-wiki` is optional. Use the Agentic Learning bridge rather than directly
  editing wiki internals.

## Standard Pipeline

```bash
python agentic-learning/scripts/learning/al.py doctor
python agentic-learning/scripts/learning/al.py bootstrap-markitdown
python agentic-learning/scripts/learning/al.py new-study <slug> --title "Title"
python agentic-learning/scripts/learning/al.py extract-refs <slug> --report <path>
python agentic-learning/scripts/learning/al.py manual-list <slug>
python agentic-learning/scripts/learning/al.py convert-paper <slug> --ref <n> --input <path>
python agentic-learning/scripts/learning/al.py synthesis-pack <slug>
python agentic-learning/scripts/learning/al.py synthesis-validate <slug> --guide <path>
python agentic-learning/scripts/learning/al.py lecture-scaffold <slug> --guide <path>
python agentic-learning/scripts/learning/al.py lecture-validate <slug>
```

## OpenCode Commands

Use `/al-*` commands for Agentic Learning. Use `/wiki-*` commands only when an
optional `agent-wiki` backend is present.

MarkItDown is the native conversion backend. Use `/al-bootstrap-markitdown` once
per checkout if the local CLI is not installed, then `/al-convert-paper` for PDF
or document conversion.

## Privacy Before Publishing

Run:

```bash
python agentic-learning/scripts/learning/al.py privacy-scan --root .
```

Also verify that no study data, PDFs, private reports, converted papers, or
private lecture artifacts are tracked in the public release.
