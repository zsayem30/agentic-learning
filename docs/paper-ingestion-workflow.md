# Paper Ingestion Workflow

Paper ingestion turns a source research report into a reference manifest and a
set of converted Markdown sources. The goal is not to summarize papers; it is to
preserve provenance and make later synthesis auditable.

## Inputs

Place the source report in the study workspace:

```text
agentic-learning/studies/<slug>/sources/reports/report.md
```

The report should contain a references or bibliography section when possible.
The extractor also falls back to DOI, arXiv, and URL detection if numbered
references are not present.

## Extract References

```bash
python agentic-learning/scripts/learning/al.py extract-refs <slug> --report <report.md>
```

This writes:

```text
agentic-learning/studies/<slug>/knowledge/paper_ingestion_manifest.yaml
```

Each reference record contains a reference number, raw citation, detected DOI,
detected arXiv id, URLs, status, and eventual local Markdown path.

## Write Manual Checklist

```bash
python agentic-learning/scripts/learning/al.py manual-list <slug>
```

The checklist lives at:

```text
agentic-learning/studies/<slug>/sources/papers/MANUAL_DOWNLOADS.md
```

Use it for sources that require manual retrieval, credentials, institutional
access, or user judgment.

## Convert A Paper

```bash
python agentic-learning/scripts/learning/al.py convert-paper <slug> --ref 1 --input .paper-inbox/ref_001.pdf
```

The default output path is:

```text
agentic-learning/studies/<slug>/sources/papers/ref_001/source.md
```

The command wraps the converted Markdown with frontmatter and marks the
reference as `converted` in the manifest.

## Register Existing Markdown

If conversion happened elsewhere:

```bash
python agentic-learning/scripts/learning/al.py mark-converted <slug> --ref 1 --md-path <path>
```

Use this only for Markdown sources whose provenance is clear.

## Check Status

```bash
python agentic-learning/scripts/learning/al.py paper-status <slug> --show-refs
```

Status values are intentionally simple in v0:

| Status | Meaning |
|---|---|
| `extracted` | Candidate reference exists but no converted Markdown is registered. |
| `converted` | Local Markdown is registered for the reference. |

## Agent Rules

The `research-source-ingester` should:

- run deterministic extraction before searching manually;
- keep PDFs transient and out of version control;
- use MarkItDown as the conversion path;
- register converted Markdown in the manifest;
- report unresolved or manual references rather than fabricating coverage.
