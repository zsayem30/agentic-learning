# Command Reference

The OpenCode command layer wraps `agentic-learning/scripts/learning/al.py`.

| Command | Agent | Purpose |
|---|---|---|
| `/al-doctor` | `learning-orchestrator` | Check installation and optional integration status. |
| `/al-new-study` | `learning-orchestrator` | Create a private study workspace. |
| `/al-ingest-research-sources` | `research-source-ingester` | Extract references and write manual checklist. |
| `/al-paper-ingest-status` | `research-source-ingester` | Show paper manifest counts and refs. |
| `/al-bootstrap-markitdown` | `research-source-ingester` | Install/check local MarkItDown runtime. |
| `/al-convert-paper` | `research-source-ingester` | Convert a local document and register it. |
| `/al-synthesize-reading-guide` | `research-synthesizer` | Build synthesis pack and guide the synthesis agent. |
| `/al-lecture-scaffold` | `lecture-builder` | Scaffold lecture folders from a guide. |
| `/al-build-lecture` | `lecture-builder` | Draft/revise exactly one lecture. |
| `/al-verify-lecture` | `lecture-verifier` | Verify exactly one lecture. |
| `/al-study-lecture` | `study-guide` | Start interactive tutoring for one lecture. |
| `/al-study-log-status` | `study-guide` | Show study-log status. |
| `/al-study-finish` | `study-guide` | Consolidate study Q&A into a lecture. |
| `/al-wiki-sync` | `agent-wiki-bridge` | Submit or queue optional wiki handoff. |
| `/al-privacy-scan` | `learning-orchestrator` | Scan for private terms before publishing. |
