# Framework Design

Agentic Learning separates deterministic workflow mechanics from agent judgment.
This separation is the main design rule.

## Surfaces

| Surface | Path | Purpose |
|---|---|---|
| Framework CLI | `agentic-learning/scripts/learning/al.py` | Deterministic file, manifest, conversion, validation, and bridge operations. |
| Agents | `agentic-learning/.opencode/agents/` | Role prompts for judgment-heavy workflow steps. |
| Skills | `agentic-learning/.opencode/skills/` | Triggerable instructions for Agentic Learning and the wiki bridge. |
| Templates | `agentic-learning/templates/` | Study and guide starter shapes. |
| Study workspaces | `agentic-learning/studies/<slug>/` | Private reports, converted papers, lectures, manifests, and results. |
| Optional integration | `agentic-learning/integrations/agent_wiki/` | Compatibility wrapper and documentation for agent-wiki sync. |

## Deterministic Versus Agentic Work

| Work | Owner |
|---|---|
| Create folders and manifests | CLI |
| Extract reference candidates | CLI |
| Convert a local document with MarkItDown | CLI |
| Decide which paper copy is authoritative | Agent/user |
| Synthesize a reading order | Agent |
| Scaffold lecture folders | CLI |
| Write lecture explanations | Agent |
| Verify factual grounding | Agent plus CLI validation |
| Append study-log entries | CLI called by agent |
| Decide what to sync to agent-wiki | Bridge agent/user |

## Why Private By Default

Research reports and literature-review projects often contain unpublished ideas,
copyrighted PDFs, draft lectures, or personal learning notes. Agentic Learning
therefore ignores `agentic-learning/studies/*` by default. A user may publish a
study, but that should be an explicit repository decision rather than an
accident of the scaffold.

## Why Optional Agent-Wiki

`agent-wiki` is a durable compact-memory system. Agentic Learning can feed it
evidence summaries and handoffs, but it should not require wiki internals for
core learning work. The bridge is capability-based: it checks for a compatible
backend and queues sync records if no backend is available.
