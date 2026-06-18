# Prompting Guide

This page shows what to type in OpenCode to use Agentic Learning. It does not
ask users to run Python commands; the agents and `/al-*` commands handle
deterministic tooling.

## Short Rule

```text
You provide a study goal and a research report.
Agentic Learning agents ingest sources, convert documents, synthesize a guide,
build lectures, verify lectures, and teach interactively.
You keep each prompt scoped to one study and one workflow phase.
```

## Check Setup

```text
/al-doctor
```

If MarkItDown is not ready:

```text
/al-bootstrap-markitdown
```

Natural-language alternative:

```text
Please check whether Agentic Learning is ready to use, including MarkItDown and
the optional agent-wiki bridge. If anything is missing, fix the local setup using
the built-in Agentic Learning commands and explain what changed.
```

## Create A Study

```text
/al-new-study diffusion-basics --title "Diffusion Models Reading Program"
```

Natural-language alternative:

```text
Create a new private Agentic Learning study called `diffusion-basics` with the
title "Diffusion Models Reading Program". Show me where to place the source
research report and what the next prompt should be.
```

## Ingest A Deep Research Report

```text
/al-ingest-research-sources diffusion-basics agentic-learning/studies/diffusion-basics/sources/reports/diffusion_report.md
```

Detailed prompt:

```text
Use the research-source-ingester for the `diffusion-basics` study. Ingest the
report at `agentic-learning/studies/diffusion-basics/sources/reports/diffusion_report.md`.
Extract reference candidates, create the paper ingestion manifest, write the
manual-download checklist, and report which references still need documents or
conversion. Do not summarize the papers yet.
```

## Locate And Convert Papers

Ask the agent to find open/free sources:

```text
Use the research-source-ingester for `diffusion-basics`. Start from the paper
ingestion manifest and manual-download checklist. For each unresolved reference,
look for an open/free official PDF, HTML page, arXiv page, publisher open-access
copy, or author-hosted copy. For every source you can access and are allowed to
use, save it only in an ignored temporary paper inbox, convert it to Markdown
with Agentic Learning's MarkItDown workflow, register the conversion, and then
delete or leave the original document only in ignored storage. Do not summarize
the papers. At the end, report converted references and references that still
need manual download.
```

Convert a smaller batch:

```text
Convert the first five unresolved references for `diffusion-basics`. Use only
open/free sources. Register each Markdown conversion and stop after five attempts
or if you hit a paywall. Report exactly what remains manual.
```

Convert files you manually placed:

```text
I placed manually downloaded documents for `diffusion-basics` in `.paper-inbox/`.
Please convert and register them with MarkItDown:

- ref 1: `.paper-inbox/ref_001.pdf`
- ref 2: `.paper-inbox/ref_002.pdf`
- ref 7: `.paper-inbox/ref_007.pdf`

Do not summarize the papers. After conversion, show the paper status and tell me
which references still need manual action.
```

## Create The Study Guide

```text
/al-synthesize-reading-guide diffusion-basics
```

Detailed prompt:

```text
Use the research-synthesizer for `diffusion-basics`. Build the synthesis pack,
then write a source-grounded study guide at
`agentic-learning/studies/diffusion-basics/sources/reports/study_guide.md`.

The guide should include:
- a concise course arc;
- prerequisite assumptions;
- a reading order with required and optional references;
- a glossary of recurring terms;
- a lecture sequence using headings exactly like `### Lecture N: Title`;
- for each lecture: learning goals, required references, optional references,
  core questions, and an assignment seed;
- open questions or uncertain claims that need source checks.

Use citation markers like `[1]` for source-backed claims. Do not invent claims
that are not supported by the report or converted papers. Validate the guide when
finished and summarize any warnings.
```

## Scaffold Lectures

```text
/al-lecture-scaffold diffusion-basics --guide agentic-learning/studies/diffusion-basics/sources/reports/study_guide.md
```

Natural-language alternative:

```text
Use the lecture-builder to scaffold the lecture series for `diffusion-basics`
from `agentic-learning/studies/diffusion-basics/sources/reports/study_guide.md`.
Create the lecture folders, lecture manifest, study logs, verifier reports, and
source-provenance files. Validate the lecture-series structure and tell me which
lecture should be built first.
```

## Build One Lecture

```text
/al-build-lecture diffusion-basics 1
```

Detailed prompt:

```text
Use the lecture-builder for `diffusion-basics` Lecture 1 only. Read the study
guide, the lecture manifest, the target lecture folder, and only the converted
sources needed for this lecture. Write a detailed, source-grounded `Lecture.md`.

The lecture should include narrative position, learning objectives, core
intuition, formal setup, key equations or conceptual artifacts, a worked example,
visual explanation ideas, misconceptions, retrieval practice, exercises, and a
bridge to the next lecture.

Cite references as `[n]`. Do not draft any other lecture. Validate the lecture
structure when finished and report what still needs verifier review.
```

## Verify One Lecture

```text
/al-verify-lecture diffusion-basics 1
```

Detailed verifier prompt:

```text
Use the lecture-verifier for `diffusion-basics` Lecture 1 only. Do not rewrite
the lecture. Check the lecture against the study guide, paper manifest, cited
converted sources, source provenance, equations, assumptions, and citation
coverage. Write or update `Verifier-Report.md` with a verdict of `verified`,
`needs_revision`, or `blocked`.

For each issue, include location, problem type, supporting source or missing
evidence, and recommended fix. Validate structure and summarize whether the
lecture is ready to study.
```

## Study A Lecture

```text
/al-study-lecture diffusion-basics 1
```

Then ask learner questions:

```text
Can you explain the main intuition of this lecture in simpler terms?
```

```text
Quiz me on this section. Ask one question at a time and wait for my answer.
```

```text
Can you compare this lecture's method with the method from the previous lecture?
If the answer belongs in a future lecture that is not drafted yet, say so.
```

Check log status:

```text
/al-study-log-status diffusion-basics 1
```

## Finish A Study Session

```text
/al-study-finish diffusion-basics 1
```

Detailed finish prompt:

```text
Finish the study session for `diffusion-basics` Lecture 1. Review pending
study-log entries. Classify each entry as integrate now, defer to a future
lecture, keep in the log only, or needs source follow-up.

For entries worth integrating, edit only Lecture 1's `Lecture.md` and place the
clarification in the most relevant section. Do not create a Q&A dump at the end.
Record a consolidation event listing integrated and deferred entries. Validate
the lecture afterward and tell me whether verifier review is needed.
```

## Optional Agent-Wiki Sync

```text
/al-wiki-sync diffusion-basics
```

Natural-language alternative:

```text
Use the agent-wiki bridge for `diffusion-basics`. If a compatible agent-wiki is
available, submit a handoff with study evidence paths and verification. If no
wiki backend is configured, queue the sync record and tell me where it was saved.
Do not directly edit wiki internals.
```

## Privacy Before Publishing

```text
/al-privacy-scan --term "<private project term>" --term "<private author name>"
```

Natural-language prompt:

```text
Before I publish, scan the Agentic Learning repository for these private terms:
`<term one>`, `<term two>`, and `<term three>`. Do not inspect ignored binary
artifacts or generated docs builds. Report any hits with file paths and do not
commit or publish until the scan is clean.
```

## Full Copy/Paste Pipeline

```text
/al-doctor
```

```text
/al-bootstrap-markitdown
```

```text
/al-new-study diffusion-basics --title "Diffusion Models Reading Program"
```

```text
/al-ingest-research-sources diffusion-basics agentic-learning/studies/diffusion-basics/sources/reports/diffusion_report.md
```

```text
Use the research-source-ingester for `diffusion-basics`. Convert the first five
unresolved references that have open/free sources. Use MarkItDown, register each
conversion, and report what remains manual. Do not summarize papers.
```

```text
/al-synthesize-reading-guide diffusion-basics
```

```text
Use the research-synthesizer for `diffusion-basics`. Write a source-grounded
study guide with a reading order and `### Lecture N: Title` headings. Validate it
when finished.
```

```text
/al-lecture-scaffold diffusion-basics --guide agentic-learning/studies/diffusion-basics/sources/reports/study_guide.md
```

```text
/al-build-lecture diffusion-basics 1
```

```text
/al-verify-lecture diffusion-basics 1
```

```text
/al-study-lecture diffusion-basics 1
```

## Anti-Patterns

Avoid:

```text
Read everything and make me a course.
```

```text
Summarize all papers before registering conversions.
```

```text
Build all lectures at once.
```

Prefer:

```text
Work one study, one phase, and one lecture at a time. Preserve provenance,
validate after each phase, and keep private study artifacts out of the public
framework unless I explicitly decide to publish them.
```
