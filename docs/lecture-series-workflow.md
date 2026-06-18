# Lecture Series Workflow

Lecture-series support turns a validated study guide into a folder structure for
source-grounded teaching artifacts. Agentic Learning deliberately builds and
verifies one lecture at a time.

## Scaffold Lectures

```bash
python agentic-learning/scripts/learning/al.py lecture-scaffold <slug> --guide <guide.md>
```

The script reads `### Lecture N: Title` headings and creates:

```text
sources/lecture-series/
|-- lecture_manifest.yaml
|-- README.md
`-- lecture-01-title/
    |-- Lecture.md
    |-- Study-Log.md
    |-- Verifier-Report.md
    |-- sources.yaml
    `-- assets/
```

## Lecture.md

The scaffold includes these sections:

| Section | Purpose |
|---|---|
| Narrative Position | Where the lecture sits in the course arc. |
| Learning Objectives | Measurable objectives for the learner. |
| Core Intuition | Plain-language conceptual explanation. |
| Formal Setup | Notation, assumptions, definitions, and scope. |
| Key Equations Or Artifacts | Equations, diagrams, algorithms, or concepts. |
| Worked Example | Concrete example that operationalizes the lecture. |
| Visual Explanations | Diagrams and figure provenance. |
| Common Misconceptions | Expected confusions and corrections. |
| Retrieval Practice | Short questions and answers. |
| Exercises | Longer practice tasks. |
| Bridge To Next Lecture | Transition to the next topic. |

## Validate Lectures

```bash
python agentic-learning/scripts/learning/al.py lecture-validate <slug>
python agentic-learning/scripts/learning/al.py lecture-validate <slug> 1
```

Validation checks required files, required headings, and append-only study-log
headings. It does not verify factual correctness; the lecture-verifier agent does
that by reading sources.

## Build One Lecture

Use the `lecture-builder` agent through:

```text
/al-build-lecture <slug> 1
```

The agent should edit only the target lecture folder, cite source references as
`[n]`, and run lecture validation afterward.

## Verify One Lecture

Use the `lecture-verifier` agent through:

```text
/al-verify-lecture <slug> 1
```

The verifier writes `Verifier-Report.md` with a verdict such as `verified`,
`needs_revision`, or `blocked`.
