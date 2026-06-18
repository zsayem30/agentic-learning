# Agentic Learning Internal Rules

Agents working inside this folder should preserve the separation between:

| Surface | Purpose |
|---|---|
| `scripts/learning/` | Deterministic support tooling. |
| `.opencode/agents/` | Agent role prompts. |
| `.opencode/skills/` | Reusable skill triggers and procedures. |
| `templates/` | Study and artifact templates. |
| `studies/` | User study workspaces, ignored by default. |
| `integrations/` | Optional adapters, including agent-wiki. |

Do not make the framework depend on a specific study corpus. Keep optional
integrations capability-based and degrade gracefully when unavailable.
