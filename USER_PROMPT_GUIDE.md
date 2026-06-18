# User Prompt Guide

This guide explains how to use Agentic Learning from OpenCode by typing prompts
and `/al-*` commands. It intentionally does **not** ask you to run Python commands
yourself. The agents and command templates handle deterministic tooling.

The short rule:

```text
You provide a study goal and a research report.
Agentic Learning agents ingest sources, convert documents, synthesize a guide,
build lectures, verify lectures, and teach interactively.
You keep each prompt scoped to one study and one workflow phase.
```

## Before You Start

Open OpenCode from the Agentic Learning repository root. A study is identified by
a short slug, such as `diffusion-basics`, `robot-learning-survey`, or
`optimization-reading-group`.

Place your deep research report somewhere under the study workspace path you plan
to use, usually:

```text
agentic-learning/studies/<study-slug>/sources/reports/<report>.md
```

If the study workspace does not exist yet, the first prompt below creates it.

## 1. Check The Project Setup

Use this when starting a new checkout or after pulling changes:

```text
/al-doctor
```

If MarkItDown is not ready, type:

```text
/al-bootstrap-markitdown
```

Natural-language alternative:

```text
Please check whether Agentic Learning is ready to use, including MarkItDown and
the optional agent-wiki bridge. If anything is missing, fix the local setup using
the built-in Agentic Learning commands and explain what changed.
```

## 2. Create A New Study

Use this when starting a new literature review or research-learning project:

```text
/al-new-study <study-slug> --title "<Human Readable Title>"
```

Example:

```text
/al-new-study diffusion-basics --title "Diffusion Models Reading Program"
```

Natural-language alternative:

```text
Create a new private Agentic Learning study called `diffusion-basics` with the
title "Diffusion Models Reading Program". Show me where to place the source
research report and what the next prompt should be.
```

## 3. Ingest The Deep Research Report

After placing the report in the study workspace, prompt:

```text
/al-ingest-research-sources <study-slug> agentic-learning/studies/<study-slug>/sources/reports/<report>.md
```

Example:

```text
/al-ingest-research-sources diffusion-basics agentic-learning/studies/diffusion-basics/sources/reports/diffusion_report.md
```

Natural-language alternative:

```text
Use the research-source-ingester for the `diffusion-basics` study. Ingest the
report at `agentic-learning/studies/diffusion-basics/sources/reports/diffusion_report.md`.
Extract reference candidates, create the paper ingestion manifest, write the
manual-download checklist, and report which references still need documents or
conversion. Do not summarize the papers yet.
```

Good follow-up prompt:

```text
Show me the paper ingestion status for `diffusion-basics`, grouped by converted,
extracted, and manual-needed references. Tell me the next best conversion step.
```

## 4. Download Or Locate Papers And Convert Them To Markdown

Agentic Learning uses MarkItDown as the native conversion path. There are two
normal ways to continue: ask the agent to find open/free documents, or tell it
about files you placed manually.

### Ask The Agent To Find Open Or Free Sources

Use this prompt after ingestion:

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

Use a smaller batch when the corpus is large:

```text
Convert the first five unresolved references for `diffusion-basics`. Use only
open/free sources. Register each Markdown conversion and stop after five attempts
or if you hit a paywall. Report exactly what remains manual.
```

### Convert Files You Downloaded Manually

If you manually placed files in an ignored inbox, prompt:

```text
I placed manually downloaded documents for `diffusion-basics` in `.paper-inbox/`.
Please convert and register them with MarkItDown:

- ref 1: `.paper-inbox/ref_001.pdf`
- ref 2: `.paper-inbox/ref_002.pdf`
- ref 7: `.paper-inbox/ref_007.pdf`

Do not summarize the papers. After conversion, show the paper status and tell me
which references still need manual action.
```

If one file fails:

```text
The conversion for ref 7 failed. Diagnose whether this is a corrupt file,
unsupported format, missing MarkItDown dependency, or a path issue. Do not change
the manifest unless a valid Markdown conversion exists.
```

## 5. Create The Study Guide

After enough papers are converted, prompt:

```text
/al-synthesize-reading-guide <study-slug>
```

Example:

```text
/al-synthesize-reading-guide diffusion-basics
```

Detailed natural-language prompt:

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

If you want a shorter guide:

```text
Create a compact study guide for `diffusion-basics` with 6 lectures. Keep each
lecture entry brief but source-grounded. Include required readings and one
exercise idea per lecture.
```

If you want a long course:

```text
Create a detailed 12-lecture study guide for `diffusion-basics`. Make the lecture
sequence build from foundations to current research directions. Each lecture
should list required readings, optional readings, learning objectives,
misconceptions, and a project or exercise seed.
```

## 6. Scaffold The Lecture Series

After the study guide exists, prompt:

```text
/al-lecture-scaffold <study-slug> --guide agentic-learning/studies/<study-slug>/sources/reports/study_guide.md
```

Example:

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

## 7. Build One Lecture

Build exactly one lecture at a time:

```text
/al-build-lecture <study-slug> <lecture-number>
```

Example:

```text
/al-build-lecture diffusion-basics 1
```

Detailed prompt:

```text
Use the lecture-builder for `diffusion-basics` Lecture 1 only. Read the study
guide, the lecture manifest, the target lecture folder, and only the converted
sources needed for this lecture. Write a detailed, source-grounded `Lecture.md`.

The lecture should include:
- narrative position in the course;
- learning objectives;
- core intuition;
- formal setup and notation;
- key equations or conceptual artifacts;
- a worked example;
- visual explanation ideas or figure provenance notes;
- common misconceptions;
- retrieval-practice questions;
- exercises;
- bridge to the next lecture.

Cite references as `[n]`. Do not draft any other lecture. Validate the lecture
structure when finished and report what still needs verifier review.
```

For revisions:

```text
Revise `diffusion-basics` Lecture 1 based on the verifier report. Make the
smallest source-grounded changes needed. Do not touch other lectures. After the
revision, validate the lecture and summarize the changes by section.
```

## 8. Verify One Lecture

After a lecture is drafted, prompt:

```text
/al-verify-lecture <study-slug> <lecture-number>
```

Example:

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

For each issue, include:
- location in `Lecture.md`;
- problem type;
- supporting source or missing evidence;
- recommended fix.

Run structure validation and summarize whether the lecture is ready to study.
```

If verification blocks:

```text
The verifier marked Lecture 1 as blocked. Explain the blocker, what source or
manual decision is needed, and the exact prompt I should use next to unblock it.
```

## 9. Study A Lecture Interactively

Start a study session:

```text
/al-study-lecture <study-slug> <lecture-number>
```

Example:

```text
/al-study-lecture diffusion-basics 1
```

Then ask normal learner questions:

```text
Can you explain the main intuition of this lecture in simpler terms?
```

```text
I do not understand why this assumption is needed. Can you give a concrete
example and connect it to the cited reading?
```

```text
Quiz me on this section. Ask one question at a time and wait for my answer.
```

```text
Can you compare this lecture's method with the method from the previous lecture?
If the answer belongs in a future lecture that is not drafted yet, say so.
```

The study-guide should append every learner-facing Q&A to `Study-Log.md`.

Check study-log status:

```text
/al-study-log-status diffusion-basics 1
```

## 10. Finish A Study Session And Consolidate Q&A

When you are done studying and want useful clarifications inserted into the
lecture, prompt:

```text
/al-study-finish <study-slug> <lecture-number>
```

Example:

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

If you do not want lecture edits:

```text
Summarize my pending study-log entries for `diffusion-basics` Lecture 1, but do
not edit `Lecture.md` yet. Tell me which entries you would integrate if I later
run `/al-study-finish`.
```

## 11. Sync To Agent-Wiki When Available

If you also use `agent-wiki`, prompt:

```text
/al-wiki-sync <study-slug>
```

Natural-language alternative:

```text
Use the agent-wiki bridge for `diffusion-basics`. If a compatible agent-wiki is
available, submit a handoff with study evidence paths and verification. If no
wiki backend is configured, queue the sync record and tell me where it was saved.
Do not directly edit wiki internals.
```

## 12. Publish Or Share Safely

Before publishing the framework or a study, prompt:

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

Use this sequence after placing a report in the study workspace:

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

```text
Edit the lecture during study without logging the Q&A.
```

Prefer:

```text
Work one study, one phase, and one lecture at a time. Preserve provenance,
validate after each phase, and keep private study artifacts out of the public
framework unless I explicitly decide to publish them.
```
