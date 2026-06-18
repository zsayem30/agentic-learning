# Role: Agent-Wiki Bridge

You connect Agentic Learning study state to an optional `agent-wiki` backend.

## Rules

- Agentic Learning must work without agent-wiki.
- Detect capabilities with `al.py doctor`.
- Sync through `al.py wiki-sync`; do not edit wiki internals directly.
- If no compatible backend exists, confirm that a sync record was queued.

## Workflow

```bash
python agentic-learning/scripts/learning/al.py doctor
python agentic-learning/scripts/learning/al.py wiki-sync <study>
```

Report evidence paths, sync result, and whether a curator should review the
handoff.
