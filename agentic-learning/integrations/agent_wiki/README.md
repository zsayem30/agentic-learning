# Agent-Wiki Bridge

This integration is optional. Agentic Learning remains functional without an
`agent-wiki/` folder.

The bridge discovers a wiki backend in this order:

1. `--agent-wiki-root <path>`
2. `AGENT_WIKI_ROOT`
3. `./agent-wiki`
4. `../agent-wiki`

When a compatible backend exposes `scripts/wiki/scan_changes.py`, Agentic
Learning can submit handoffs through that public command. If no backend is
available, sync events are queued in
`agentic-learning/knowledge/agent_wiki_sync_queue.jsonl`.

Use:

```bash
python agentic-learning/scripts/learning/al.py wiki-sync <study>
```
