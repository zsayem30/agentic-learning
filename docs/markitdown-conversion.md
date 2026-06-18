# MarkItDown Conversion

MarkItDown is the native document conversion backend in Agentic Learning. The
project declares it in `pyproject.toml`, configures a MarkItDown MCP server for
OpenCode, and exposes deterministic CLI helpers for installation and conversion.

## What Is Configured

| Surface | Configuration |
|---|---|
| Python dependency | `markitdown[all]>=0.1.2` in `pyproject.toml`. |
| Local runtime | `.venv/`, created by `bootstrap-markitdown`. |
| OpenCode MCP | `markitdown` server using `uvx markitdown-mcp`. |
| CLI conversion | `al.py convert-paper`. |

## Bootstrap

```bash
python agentic-learning/scripts/learning/al.py bootstrap-markitdown
```

Check status without installing:

```bash
python agentic-learning/scripts/learning/al.py bootstrap-markitdown --check
```

Expected healthy output includes a `markitdown_cli` path under `.venv/bin/` and
`mcp_configured: true`.

## Convert A File

```bash
python agentic-learning/scripts/learning/al.py convert-paper <slug> --ref 3 --input .paper-inbox/ref_003.pdf
```

The command tries conversion in this order:

1. Python package import, when available in the running interpreter.
2. Local or system `markitdown` CLI.
3. `uvx markitdown`, only if `--allow-uvx` is passed.

The default conversion output is `sources/papers/ref_NNN/source.md` inside the
study workspace.

## Why A Local Runtime

A local ignored `.venv/` makes conversion reproducible for a checkout without
forcing users to install MarkItDown globally. It also avoids committing runtime
dependencies or generated caches.

## Privacy Notes

PDFs are ignored by default. Keep paper inboxes under `.paper-inbox/` and commit
only converted Markdown when the study itself is intentionally public.
