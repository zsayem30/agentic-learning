# Documentation Source

This directory contains the Sphinx/MyST documentation source for the Agentic
Learning Read the Docs site.

Build locally with:

```bash
python -m pip install -r docs/requirements.txt
python -m sphinx -b html docs docs/_build/html
```

Read the Docs uses `.readthedocs.yaml` at the repository root and `docs/conf.py`
as the Sphinx configuration.

Primary pages:

- `index.md`
- `installation.md`
- `getting-started.md`
- `workflow.md`
- `opencode-workflow.md`
- `prompting-guide.md`
- `framework-design.md`
- `paper-ingestion-workflow.md`
- `markitdown-conversion.md`
- `research-synthesis-workflow.md`
- `lecture-series-workflow.md`
- `study-guide-workflow.md`
- `agent-wiki-integration.md`
- `privacy.md`
- `reference/commands.md`
- `reference/scripts.md`
- `reference/templates.md`
