# Installation

Agentic Learning is installed as a standalone project. It can be used by itself,
or it can optionally connect to an `agent-wiki` checkout for durable project
memory handoffs.

## New Checkout

```bash
git clone https://github.com/zsayem30/agentic-learning
cd agentic-learning
```

Then verify the scaffold:

```bash
python agentic-learning/scripts/learning/al.py doctor
```

The doctor command should report the project root, framework root, Python
version, whether MarkItDown is installed, whether the OpenCode MCP config is
present, and whether a compatible `agent-wiki` backend was found.

## MarkItDown Runtime

MarkItDown is the native conversion backend. Install the local conversion runtime
with:

```bash
python agentic-learning/scripts/learning/al.py bootstrap-markitdown
```

This creates or updates the ignored `.venv/` environment and installs the project
with the conversion extra. Recheck conversion readiness with:

```bash
python agentic-learning/scripts/learning/al.py bootstrap-markitdown --check
```

## OpenCode

Start OpenCode from the repository root:

```bash
opencode
```

The root `opencode.json` defines the `learning-orchestrator` default agent and
the `/al-*` command set. If you edit `opencode.json`, restart OpenCode; config is
loaded at process start.

## Optional Agent-Wiki Backend

Agentic Learning does not require `agent-wiki`. If you want optional memory sync,
place or clone `agent-wiki` beside the project or set `AGENT_WIKI_ROOT`:

```bash
git clone https://github.com/zsayem30/agent-wiki ../agent-wiki
export AGENT_WIKI_ROOT=../agent-wiki
python agentic-learning/scripts/learning/al.py doctor
```

Continue with [Getting Started](getting-started.md) after installation.
