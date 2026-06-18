# Getting Started

This page assumes the scaffold is already installed. If it is not, start with
[Installation](installation.md).

## First Session Shape

A clean Agentic Learning checkout keeps framework code, private study artifacts,
and optional memory integration separate:

```text
agentic-learning/
|-- opencode.json                  # active OpenCode harness config
|-- AGENTS.md                      # root agent contract
|-- docs/                          # Read the Docs documentation source
|-- agentic-learning/              # reusable framework assets
|   |-- scripts/learning/al.py     # deterministic support CLI
|   |-- .opencode/agents/          # role prompts
|   |-- .opencode/skills/          # skill triggers
|   |-- templates/                 # study and guide templates
|   |-- integrations/agent_wiki/   # optional wiki bridge
|   |-- knowledge/                 # framework-level queues
|   `-- studies/                  # private-by-default study workspaces
`-- .readthedocs.yaml              # RTD build config
```

Study data is ignored by default. Create a new private study workspace with:

```bash
python agentic-learning/scripts/learning/al.py new-study demo-study --title "Demo Study"
```

The generated study looks like this:

```text
agentic-learning/studies/demo-study/
|-- study.yaml
|-- README.md
|-- sources/
|   |-- reports/
|   |-- papers/
|   `-- lecture-series/
|-- knowledge/
`-- results/
```

## Add A Research Report

Place a deep research report in `sources/reports/`:

```text
agentic-learning/studies/demo-study/sources/reports/report.md
```

Then run the first deterministic step:

```bash
python agentic-learning/scripts/learning/al.py ingest-report demo-study \
  agentic-learning/studies/demo-study/sources/reports/report.md
```

This extracts reference candidates, writes
`knowledge/paper_ingestion_manifest.yaml`, creates a manual-download checklist,
and prints paper-ingestion counts.

## Continue In OpenCode

Launch OpenCode from the repo root and use:

```text
/al-doctor
/al-new-study demo-study --title "Demo Study"
/al-ingest-research-sources demo-study agentic-learning/studies/demo-study/sources/reports/report.md
```

The normal loop is:

```text
deep research report
  -> extract and convert references
  -> build a synthesis pack
  -> write a study guide
  -> scaffold lectures
  -> build and verify one lecture at a time
  -> study interactively with logged Q&A
  -> optionally sync durable state to agent-wiki
```

Continue with [Workflow](workflow.md) for the full sequence.
