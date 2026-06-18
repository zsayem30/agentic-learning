---
name: agent-wiki-bridge
description: Use when syncing Agentic Learning study state into an optional agent-wiki backend or checking agent-wiki bridge compatibility.
---

# Agent-Wiki Bridge Skill

Agentic Learning uses `agent-wiki` only through a compatibility bridge.

```bash
python agentic-learning/scripts/learning/al.py doctor
python agentic-learning/scripts/learning/al.py wiki-sync <study>
```

If the backend is missing, the bridge queues a sync record under
`agentic-learning/knowledge/agent_wiki_sync_queue.jsonl`.
