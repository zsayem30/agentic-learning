# Agentic Learning Workflow

Agentic Learning is organized around one private study workspace at a time.

## 1. Create A Study

```bash
python agentic-learning/scripts/learning/al.py new-study <slug> --title "Study Title"
```

Place the deep research report in:

```text
agentic-learning/studies/<slug>/sources/reports/
```

## 2. Ingest Research Sources

```bash
python agentic-learning/scripts/learning/al.py extract-refs <slug> --report <report.md>
python agentic-learning/scripts/learning/al.py manual-list <slug>
python agentic-learning/scripts/learning/al.py paper-status <slug> --show-refs
```

MarkItDown is the native conversion backend. Install/check it once per checkout:

```bash
python agentic-learning/scripts/learning/al.py bootstrap-markitdown
```

Agents should then locate open/free copies, convert them to Markdown with
MarkItDown, and register conversions with:

```bash
python agentic-learning/scripts/learning/al.py convert-paper <slug> --ref <n> --input <path-to-pdf-or-doc>
```

If you already have a Markdown conversion, register it directly:

```bash
python agentic-learning/scripts/learning/al.py mark-converted <slug> --ref <n> --md-path <path>
```

## 3. Synthesize A Guide

```bash
python agentic-learning/scripts/learning/al.py synthesis-pack <slug>
```

The research-synthesizer agent reads the pack and converted papers, writes a
study guide under `sources/reports/`, and validates it:

```bash
python agentic-learning/scripts/learning/al.py synthesis-validate <slug> --guide <guide.md> --strict
```

## 4. Build Lectures

```bash
python agentic-learning/scripts/learning/al.py lecture-scaffold <slug> --guide <guide.md>
python agentic-learning/scripts/learning/al.py lecture-validate <slug>
```

Build and verify exactly one lecture at a time.

## 5. Study Interactively

```bash
python agentic-learning/scripts/learning/al.py study-context <slug> 1
python agentic-learning/scripts/learning/al.py study-log-status <slug> 1
python agentic-learning/scripts/learning/al.py study-consolidation-pack <slug> 1
```

The study-guide agent appends every learner-facing answer to `Study-Log.md` and
edits `Lecture.md` only during an explicit finish workflow.

## 6. Optional Wiki Sync

```bash
python agentic-learning/scripts/learning/al.py wiki-sync <slug>
```

If a compatible `agent-wiki` exists, the bridge submits a handoff. Otherwise, it
queues a sync event for later.
