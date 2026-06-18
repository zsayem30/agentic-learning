# Privacy And Release Checklist

Before publishing Agentic Learning:

1. Confirm `agentic-learning/studies/*` is not included unless intentionally
   public.
2. Confirm no PDFs, converted paper corpora, private reports, or lecture drafts
   are included.
3. Run a privacy scan with project-specific terms:

```bash
python agentic-learning/scripts/learning/al.py privacy-scan --root . --term "private keyword"
```

4. Run the doctor and validation checks:

```bash
python agentic-learning/scripts/learning/al.py doctor
python -m py_compile agentic-learning/scripts/learning/al.py
python -m json.tool opencode.json > /dev/null
```

Study data is ignored by default to reduce accidental publication risk.
MarkItDown runtime caches under `.opencode/uv-cache/`, `.opencode/uv-tools/`,
and `.venv/` are ignored and should not be published.
