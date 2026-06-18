# Template Reference

Templates live under:

```text
agentic-learning/templates/
```

## Study Template

```text
agentic-learning/templates/study/study.yaml
```

The template documents the expected study metadata shape:

| Field | Purpose |
|---|---|
| `schema_version` | Template/schema version. |
| `slug` | Stable study identifier. |
| `title` | Human-facing study title. |
| `status` | Study lifecycle status. |
| `privacy` | Default privacy posture. |
| `paths` | Standard workspace paths. |

## Study Guide Outline

```text
agentic-learning/templates/study/study_guide_outline.md
```

Use this as a starting point when asking the research-synthesizer to produce a
guide. The critical scaffold requirement is the lecture heading format:

```md
### Lecture 1: First Lecture Title
```

## Agent Prompts

Agent prompts live under:

```text
agentic-learning/.opencode/agents/
```

They are not templates to copy into studies; they are active role definitions
loaded by the root `opencode.json`.

## Skills

Skills live under:

```text
agentic-learning/.opencode/skills/
```

They give OpenCode targeted instructions when the user asks about Agentic
Learning workflows or optional wiki sync.
