---
name: agentic-learning
description: Use when working with Agentic Learning studies, /al-* commands, paper ingestion, research synthesis, lecture building, lecture verification, or study-guide Q&A.
---

# Agentic Learning Skill

Use the deterministic CLI first:

```bash
python agentic-learning/scripts/learning/al.py doctor
```

Core sequence:

```bash
python agentic-learning/scripts/learning/al.py new-study <slug> --title "Title"
python agentic-learning/scripts/learning/al.py extract-refs <slug> --report <report.md>
python agentic-learning/scripts/learning/al.py manual-list <slug>
python agentic-learning/scripts/learning/al.py bootstrap-markitdown --check
python agentic-learning/scripts/learning/al.py convert-paper <slug> --ref <n> --input <path>
python agentic-learning/scripts/learning/al.py synthesis-pack <slug>
python agentic-learning/scripts/learning/al.py synthesis-validate <slug> --guide <guide.md>
python agentic-learning/scripts/learning/al.py lecture-scaffold <slug> --guide <guide.md>
python agentic-learning/scripts/learning/al.py lecture-validate <slug>
```

Keep study data private by default. Do not add private reports or paper corpora
to the public scaffold.
