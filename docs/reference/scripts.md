# Script Reference

All deterministic support commands are implemented in:

```text
agentic-learning/scripts/learning/al.py
```

## doctor

```bash
python agentic-learning/scripts/learning/al.py doctor
python agentic-learning/scripts/learning/al.py doctor --json
```

Reports framework path, Python/YAML availability, MarkItDown status, MCP config,
and optional `agent-wiki` discovery.

## bootstrap-markitdown

```bash
python agentic-learning/scripts/learning/al.py bootstrap-markitdown
python agentic-learning/scripts/learning/al.py bootstrap-markitdown --check
```

Creates the local `.venv/` and installs conversion dependencies.

## new-study

```bash
python agentic-learning/scripts/learning/al.py new-study <slug> --title "Title"
```

Creates the private study workspace and `study.yaml`.

## ingest-report / extract-refs / manual-list

```bash
python agentic-learning/scripts/learning/al.py ingest-report <slug> <report.md>
python agentic-learning/scripts/learning/al.py extract-refs <slug> --report <report.md>
python agentic-learning/scripts/learning/al.py manual-list <slug>
```

Populate the paper-ingestion manifest and manual checklist.

## convert-paper / mark-converted

```bash
python agentic-learning/scripts/learning/al.py convert-paper <slug> --ref 1 --input <file>
python agentic-learning/scripts/learning/al.py mark-converted <slug> --ref 1 --md-path <source.md>
```

Convert with MarkItDown or register existing Markdown.

## synthesis-pack / synthesis-validate

```bash
python agentic-learning/scripts/learning/al.py synthesis-pack <slug>
python agentic-learning/scripts/learning/al.py synthesis-validate <slug> --guide <guide.md> --strict
```

Build and validate study-guide evidence surfaces.

## lecture-scaffold / lecture-validate

```bash
python agentic-learning/scripts/learning/al.py lecture-scaffold <slug> --guide <guide.md>
python agentic-learning/scripts/learning/al.py lecture-validate <slug> 1
```

Create and validate lecture-series structure.

## study-context / study-append / study-finish helpers

```bash
python agentic-learning/scripts/learning/al.py study-context <slug> 1
python agentic-learning/scripts/learning/al.py study-append <slug> 1 --json-stdin
python agentic-learning/scripts/learning/al.py study-consolidation-pack <slug> 1
python agentic-learning/scripts/learning/al.py study-record-consolidation <slug> 1 --integrated SG-...
```

Support interactive tutoring and append-only study logs.

## wiki-sync

```bash
python agentic-learning/scripts/learning/al.py wiki-sync <slug>
```

Submit or queue an optional `agent-wiki` handoff.

## privacy-scan

```bash
python agentic-learning/scripts/learning/al.py privacy-scan --root . --term "private keyword"
```

Scan publishable surfaces for private terms.
