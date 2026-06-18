# OpenCode Workflow

Agentic Learning ships with a root `opencode.json` configured for OpenCode-native
use. OpenCode should be launched from the repository root.

## Agents

| Agent | Purpose |
|---|---|
| `learning-orchestrator` | Default coordinator for the pipeline. |
| `research-source-ingester` | Reference extraction, conversion, and paper status. |
| `research-synthesizer` | Study-guide writing from reports and converted papers. |
| `lecture-builder` | One-lecture drafting and revision. |
| `lecture-verifier` | One-lecture factual and provenance verification. |
| `study-guide` | Interactive Q&A, study-log append, and finish consolidation. |
| `agent-wiki-bridge` | Optional sync to a compatible wiki backend. |

## Commands

All Agentic Learning commands use the `/al-*` prefix so they do not collide with
`/wiki-*` commands from optional memory backends.

```text
/al-doctor
/al-new-study <slug> --title "Title"
/al-ingest-research-sources <slug> <report.md>
/al-bootstrap-markitdown
/al-convert-paper <slug> --ref <n> --input <file>
/al-synthesize-reading-guide <slug>
/al-lecture-scaffold <slug> --guide <guide.md>
/al-build-lecture <slug> <n>
/al-verify-lecture <slug> <n>
/al-study-lecture <slug> <n>
/al-study-log-status <slug> <n>
/al-study-finish <slug> <n>
/al-wiki-sync <slug>
/al-privacy-scan --term "private keyword"
```

## Restart After Config Edits

OpenCode loads config once. After editing `opencode.json`, agent files, skills,
MCP config, or permission rules, quit and restart OpenCode.
