# Agentic Learning

`Agentic Learning` is a standalone, agent-assisted framework for converting a
deep research report into a private, source-grounded learning program. It gives
OpenCode agents deterministic support tools for reference extraction, document
conversion, synthesis-pack generation, lecture-series scaffolding, lecture
verification, interactive study logs, and optional `agent-wiki` sync.

The framework is intentionally topic-neutral. A public checkout contains the
workflow, agents, prompts, templates, and documentation; private research reports,
converted papers, lecture drafts, and learner Q&A live inside ignored study
workspaces.

The first version focuses on OpenCode-native use:

- `/al-*` commands for one-study-at-a-time workflows;
- MarkItDown as the native conversion backend;
- private-by-default study workspaces under `agentic-learning/studies/`;
- role prompts for ingestion, synthesis, lecture building, verification, study
  tutoring, and optional wiki sync;
- a compatibility bridge that can submit durable study state to `agent-wiki`
  when a compatible backend is present.

```{toctree}
:maxdepth: 2
:caption: Start Here

installation
getting-started
workflow
opencode-workflow
prompting-guide
```

```{toctree}
:maxdepth: 2
:caption: Design

framework-design
project-layout
paper-ingestion-workflow
markitdown-conversion
research-synthesis-workflow
lecture-series-workflow
study-guide-workflow
agent-wiki-integration
privacy
```

```{toctree}
:maxdepth: 2
:caption: Reference

reference/commands
reference/scripts
reference/templates
readthedocs
faq
roadmap
```
