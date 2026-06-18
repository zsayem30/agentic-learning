# Roadmap

Agentic Learning v0 is a standalone scaffold. Future work should preserve the
same boundaries: deterministic scripts for mechanical work, agents for judgment,
private-by-default study workspaces, and optional memory integrations.

## Near-Term

- Add resolver plugins for open-access paper discovery.
- Add stricter study-guide schema validation.
- Add richer lecture-pack generation from converted papers.
- Add structured verifier reports with machine-readable verdicts.
- Add tests around study-log consolidation and manifest updates.

## Medium-Term

- Add a packaging entry point such as `agentic-learning` or `al`.
- Add a small synthetic demo study that contains no private research idea.
- Add CI for docs build, privacy scan, JSON validation, and CLI smoke tests.
- Add bridge adapters for other durable-memory or note systems.

## Non-Goals For The Scaffold

- Do not bundle private research corpora.
- Do not make `agent-wiki` mandatory.
- Do not treat generated study guides as verified truth without citations.
- Do not commit PDFs by default.
