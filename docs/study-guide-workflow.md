# Study-Guide Workflow

The `study-guide` agent is an interactive teacher for one active lecture. It
answers learner questions, appends every learner-facing answer to `Study-Log.md`,
and edits `Lecture.md` only during an explicit finish workflow.

## Start A Session

```bash
python agentic-learning/scripts/learning/al.py study-context <slug> 1
```

The context command prints the active lecture folder, lecture status, section
outline, and study-log status. The agent should then read only the current
lecture folder and routed sources needed for the user's question.

## Append Q&A

After each answer, the agent appends a study-log entry:

```bash
python agentic-learning/scripts/learning/al.py study-append <slug> 1 --json-stdin
```

The entry contains the question, answer, section, citations, follow-up note, and
pending-consolidation status.

## Check Status

```bash
python agentic-learning/scripts/learning/al.py study-log-status <slug> 1
```

The output lists total entries, consolidation events, and pending entries.

## Finish A Session

```bash
python agentic-learning/scripts/learning/al.py study-consolidation-pack <slug> 1
```

The agent should classify entries as:

| Classification | Action |
|---|---|
| integrate | Insert the durable clarification into the right `Lecture.md` section. |
| defer | Record that the answer belongs in a later lecture or source check. |
| log only | Keep the answer in `Study-Log.md` but do not alter the lecture. |
| follow-up | Mark unresolved evidence or verification needs. |

After editing, record consolidation:

```bash
python agentic-learning/scripts/learning/al.py study-record-consolidation <slug> 1 \
  --integrated SG-... \
  --sections "Core Intuition" \
  --verification "lecture validation passed; verifier review required"
```

Then run lecture validation and ask the verifier to re-check changed content.
