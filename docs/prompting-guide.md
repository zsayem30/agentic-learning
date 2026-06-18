# Prompting Guide

Agentic Learning works best when prompts name one study, one phase, and the
expected durable artifact.

## Good Prompts

```text
Create a new study called diffusion-basics and ingest this report:
agentic-learning/studies/diffusion-basics/sources/reports/report.md
```

```text
Use the research-synthesizer to write a source-grounded study guide for
diffusion-basics. Keep lecture headings in the `### Lecture N: Title` format.
```

```text
Build Lecture 2 only. Use citations from the paper manifest and run lecture
validation afterward.
```

```text
Start a study session for diffusion-basics Lecture 1. Log every answer to the
study log.
```

## Avoid Vague Prompts

Avoid asking an agent to "read everything" or "make the course" without naming
the study, target artifact, and validation command. Agentic Learning is designed
for routed, one-step-at-a-time workflows.

## Useful Framing

| Need | Prompt Shape |
|---|---|
| Ingest sources | "Run `/al-ingest-research-sources <study> <report>` and report unresolved references." |
| Synthesize guide | "Write `study_guide.md` from the synthesis pack and converted papers; validate strict." |
| Build lecture | "Edit only Lecture N and cite references as `[n]`." |
| Verify lecture | "Do not rewrite the lecture; write `Verifier-Report.md`." |
| Study interactively | "Answer as a teacher and append each Q&A." |
| Publish safely | "Run privacy scan with these terms before commit." |
