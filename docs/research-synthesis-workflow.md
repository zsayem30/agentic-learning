# Research Synthesis Workflow

Research synthesis turns the source report, paper manifest, and converted papers
into a study guide. The deterministic script builds a synthesis pack; the agent
writes the guide.

## Build A Synthesis Pack

```bash
python agentic-learning/scripts/learning/al.py synthesis-pack <slug>
```

The pack is written to:

```text
agentic-learning/studies/<slug>/sources/reports/synthesis_pack.md
```

It contains the source report path and the current reference inventory. It is a
mechanical evidence map, not a finished interpretation.

## Write A Study Guide

The `research-synthesizer` agent should read:

- the source report;
- `synthesis_pack.md`;
- the paper-ingestion manifest;
- only the converted papers needed for the guide.

The guide should live under `sources/reports/`, usually:

```text
agentic-learning/studies/<slug>/sources/reports/study_guide.md
```

## Required Guide Shape

The lecture scaffold parser expects headings like:

```md
### Lecture 1: Foundations
### Lecture 2: Core Methods
### Lecture 3: Applications
```

The guide should also include:

| Section | Purpose |
|---|---|
| Course arc | Explain the learning path and dependencies. |
| Reading order | Order papers and report sections for comprehension. |
| Lecture outline | Provide lecture titles, goals, and source references. |
| Open questions | Mark unresolved or source-uncertain areas. |
| Project ideas | Optional implementation or experiment directions. |

## Validate The Guide

```bash
python agentic-learning/scripts/learning/al.py synthesis-validate <slug> --guide <guide.md> --strict
```

Strict validation expects at least one citation marker such as `[1]` and lecture
headings in the expected format.
