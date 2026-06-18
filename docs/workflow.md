# Workflow

Agentic Learning is organized around one private study workspace at a time. The
CLI performs deterministic file and manifest operations; agents perform judgment
heavy tasks such as synthesis, teaching, and verification.

## End-To-End Flow

```{mermaid}
flowchart TD
    A[Deep research report] --> B[Extract references]
    B --> C[Resolve/download or manually place papers]
    C --> D[Convert with MarkItDown]
    D --> E[Build synthesis pack]
    E --> F[Write study guide]
    F --> G[Scaffold lecture series]
    G --> H[Build one lecture]
    H --> I[Verify one lecture]
    I --> J[Study-guide Q&A]
    J --> K[Study-finish consolidation]
    K --> L[Optional agent-wiki sync]
```

## 1. Create A Study

```bash
python agentic-learning/scripts/learning/al.py new-study <slug> --title "Study Title"
```

Keep the slug stable. It becomes the workspace directory name and appears in
manifests, lecture frontmatter, and optional wiki sync records.

## 2. Ingest Research Sources

```bash
python agentic-learning/scripts/learning/al.py ingest-report <slug> <report.md>
python agentic-learning/scripts/learning/al.py paper-status <slug> --show-refs
```

The ingestion step is intentionally conservative. It extracts candidate
references and writes a manual checklist; it does not pretend that every source
has already been downloaded or converted.

## 3. Convert Papers

Install or check MarkItDown:

```bash
python agentic-learning/scripts/learning/al.py bootstrap-markitdown --check
```

Convert one paper or document:

```bash
python agentic-learning/scripts/learning/al.py convert-paper <slug> --ref 1 --input .paper-inbox/ref_001.pdf
```

The conversion is registered in the paper-ingestion manifest. PDFs and inboxes
are ignored by default.

## 4. Synthesize A Guide

```bash
python agentic-learning/scripts/learning/al.py synthesis-pack <slug>
```

The research-synthesizer agent reads the source report, synthesis pack, and
converted papers. It writes a study guide with a reading order and lecture
headings in this format:

```md
### Lecture 1: Foundations
```

Validate the guide:

```bash
python agentic-learning/scripts/learning/al.py synthesis-validate <slug> --guide <guide.md> --strict
```

## 5. Build Lectures

```bash
python agentic-learning/scripts/learning/al.py lecture-scaffold <slug> --guide <guide.md>
python agentic-learning/scripts/learning/al.py lecture-validate <slug>
```

Build and verify exactly one lecture at a time. Lecture folders contain
`Lecture.md`, `Study-Log.md`, `Verifier-Report.md`, `sources.yaml`, and `assets/`.

## 6. Study Interactively

```bash
python agentic-learning/scripts/learning/al.py study-context <slug> 1
python agentic-learning/scripts/learning/al.py study-log-status <slug> 1
```

The study-guide agent answers learner questions from the active lecture and
routed sources, then appends each learner-facing Q&A to `Study-Log.md`.

## 7. Finish A Study Session

```bash
python agentic-learning/scripts/learning/al.py study-consolidation-pack <slug> 1
```

The study-guide agent classifies pending entries, edits only that lecture's
`Lecture.md`, records consolidation, and runs lecture validation.

## 8. Optional Wiki Sync

```bash
python agentic-learning/scripts/learning/al.py wiki-sync <slug>
```

If a compatible `agent-wiki` exists, the bridge submits a handoff. Otherwise it
queues a sync event for later.
