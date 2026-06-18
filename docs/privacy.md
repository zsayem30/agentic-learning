# Privacy

Agentic Learning is designed for literature reviews and research projects that
may contain unpublished ideas, copyrighted source files, private notes, or
learner-specific Q&A. The public scaffold therefore treats study workspaces as
private by default.

## Ignored By Default

The root `.gitignore` excludes:

| Pattern | Reason |
|---|---|
| `agentic-learning/studies/*` | Study reports, papers, lectures, manifests, and notes are private unless explicitly published. |
| `**/*.pdf` | PDFs are often copyrighted or licensed. |
| `.paper-inbox/` | Temporary manually downloaded papers. |
| `.paper-ingest/` | Temporary ingestion artifacts. |
| `.venv/` | Local conversion/runtime environment. |
| `.opencode/uv-cache/` and `.opencode/uv-tools/` | OpenCode/uv runtime caches. |
| `agent-wiki/` | Optional backend clone, not part of the public scaffold. |

## Privacy Scan

Run project-specific privacy scans before publishing:

```bash
python agentic-learning/scripts/learning/al.py privacy-scan --root . --term "private keyword"
```

Use repeated `--term` arguments for project names, unpublished methods, paper
titles, collaborator names, or proprietary terms.

## Publishing A Study

To publish a study intentionally, remove or narrow the ignore rule for that
specific workspace and audit every file. Do not publish PDFs or converted sources
unless you have the right to distribute them.
