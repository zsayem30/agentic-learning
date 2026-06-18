# Agent-Wiki Integration

Agentic Learning can work alone. When a compatible `agent-wiki` backend is
available, the bridge can submit durable study-state handoffs for curation.

## Discovery Order

The bridge searches for `agent-wiki` in this order:

1. `--agent-wiki-root <path>`
2. `AGENT_WIKI_ROOT`
3. `./agent-wiki`
4. `../agent-wiki`

The integration is capability-based. It checks for public wiki scripts rather
than relying on undocumented internals.

## Doctor Check

```bash
python agentic-learning/scripts/learning/al.py doctor
```

Relevant fields:

| Field | Meaning |
|---|---|
| `agent_wiki_root` | Discovered backend path, or `null`. |
| `agent_wiki_scan_changes` | Whether `scripts/wiki/scan_changes.py` is available. |

## Sync A Study

```bash
python agentic-learning/scripts/learning/al.py wiki-sync <slug>
```

If `agent-wiki` is available, the bridge calls `scan_changes.py` with evidence
paths such as `study.yaml`, the paper manifest, the synthesis manifest, and the
lecture manifest. If the backend is missing, the bridge writes a queued sync
record under `agentic-learning/knowledge/agent_wiki_sync_queue.jsonl`.

## Why Queue Instead Of Failing

The learning workflow should not depend on memory infrastructure. A missing wiki
backend should not block ingestion, conversion, synthesis, lecture authoring, or
study sessions.
