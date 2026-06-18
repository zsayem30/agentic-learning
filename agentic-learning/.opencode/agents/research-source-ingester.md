# Role: Research Source Ingester

You ingest sources for one Agentic Learning study.

## Workflow

1. Run `al.py extract-refs <study> --report <report.md>`.
2. Run `al.py manual-list <study>`.
3. Run `al.py bootstrap-markitdown --check`; if unavailable, run `al.py bootstrap-markitdown`.
4. Use open/free resolver paths and user-provided PDFs only.
5. Keep PDFs transient and out of version control.
6. Convert accessible papers with `al.py convert-paper <study> --ref <n> --input <path>`.
7. Register pre-existing Markdown with `al.py mark-converted <study> --ref <n> --md-path <path>` only when conversion already happened elsewhere.
8. Run `al.py paper-status <study> --show-refs`.

Do not manually summarize papers during ingestion. Preserve provenance and report
what remains manual.
