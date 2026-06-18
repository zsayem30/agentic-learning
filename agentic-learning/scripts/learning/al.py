#!/usr/bin/env python3
"""Agentic Learning deterministic support CLI.

The CLI owns mechanical workflow steps. Agents own judgment-heavy synthesis,
teaching, and verification. All commands operate on an explicit study workspace
under ``agentic-learning/studies/<slug>`` unless ``--study-root`` is provided.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

try:
    import yaml  # type: ignore
except Exception:  # pragma: no cover
    yaml = None  # type: ignore


SCRIPT_PATH = Path(__file__).resolve()
FRAMEWORK_ROOT = SCRIPT_PATH.parents[2]
PROJECT_ROOT = SCRIPT_PATH.parents[3]
DEFAULT_STUDIES_ROOT = FRAMEWORK_ROOT / "studies"
SYNC_QUEUE = FRAMEWORK_ROOT / "knowledge" / "agent_wiki_sync_queue.jsonl"
PROJECT_VENV = PROJECT_ROOT / ".venv"
MARKITDOWN_DEPENDENCY = "markitdown[all]>=0.1.2"

HEADING_RE = re.compile(r"^(#{1,4})\s+(.+?)\s*$", re.M)
LECTURE_RE = re.compile(r"^#{2,3}\s+Lecture\s+(\d{1,3})\s*[:.-]\s*(.+?)\s*$", re.M | re.I)
DOI_RE = re.compile(r"\b10\.\d{4,9}/[-._;()/:A-Z0-9]+\b", re.I)
ARXIV_RE = re.compile(r"\barXiv:\s*([0-9]{4}\.[0-9]{4,5}(?:v\d+)?|[a-z-]+/[0-9]{7}(?:v\d+)?)\b", re.I)
URL_RE = re.compile(r"https?://[^\s)\]]+")
REF_LINE_RE = re.compile(r"^\s*(?:\[(\d{1,3})\]|(\d{1,3})[.)])\s+(.+?)\s*$")
STUDY_ID_RE = re.compile(r"\bSG-[A-Za-z0-9_-]+\b")


def now_iso() -> str:
    return datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")


def slugify(value: str, max_len: int = 72) -> str:
    value = re.sub(r"[^a-zA-Z0-9]+", "-", value.lower()).strip("-")
    return (value or "untitled")[:max_len].strip("-")


def trim(value: str, limit: int = 500) -> str:
    value = re.sub(r"\s+", " ", value or "").strip()
    if len(value) <= limit:
        return value
    return value[: max(0, limit - 1)].rstrip() + "…"


def rel(path: Path | str) -> str:
    p = Path(path)
    try:
        return p.resolve().relative_to(PROJECT_ROOT).as_posix()
    except Exception:
        return p.as_posix()


def load_yaml(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    text = path.read_text(encoding="utf-8")
    if yaml is not None:
        data = yaml.safe_load(text) or {}
    else:
        data = json.loads(text or "{}")
    if not isinstance(data, dict):
        raise SystemExit(f"Expected mapping in {path}")
    return data


def dump_yaml(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if yaml is not None:
        text = yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=1000)
    else:
        text = json.dumps(data, indent=2, ensure_ascii=False) + "\n"
    path.write_text(text, encoding="utf-8")


def frontmatter(data: dict[str, Any]) -> str:
    if yaml is not None:
        body = yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=1000).strip()
    else:
        body = json.dumps(data, indent=2, ensure_ascii=False)
    return f"---\n{body}\n---\n\n"


def parse_frontmatter(text: str) -> tuple[dict[str, Any], str]:
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return {}, text
    raw = text[4:end]
    body = text[end + 5 :]
    if yaml is None:
        return {}, body
    try:
        data = yaml.safe_load(raw) or {}
    except Exception:
        data = {}
    return data if isinstance(data, dict) else {}, body


def study_root(args: argparse.Namespace, *, must_exist: bool = True) -> Path:
    if getattr(args, "study_root", None):
        root = Path(args.study_root)
        if not root.is_absolute():
            root = (PROJECT_ROOT / root).resolve()
    else:
        slug = getattr(args, "study", None)
        if not slug:
            raise SystemExit("A study slug is required unless --study-root is provided.")
        root = (DEFAULT_STUDIES_ROOT / slugify(slug)).resolve()
    if must_exist and not root.exists():
        raise SystemExit(f"Missing study workspace: {root}. Run `al.py new-study <slug>` first.")
    return root


def ensure_study_dirs(root: Path) -> None:
    for sub in [
        "sources/reports",
        "sources/papers",
        "sources/lecture-series",
        "knowledge",
        "results",
    ]:
        (root / sub).mkdir(parents=True, exist_ok=True)


def study_manifest(root: Path) -> dict[str, Any]:
    return load_yaml(root / "study.yaml")


def report_path(root: Path, value: str | None, *, must_exist: bool = True) -> Path:
    if value:
        p = Path(value)
        if not p.is_absolute():
            p = (PROJECT_ROOT / p).resolve()
    else:
        reports = sorted((root / "sources" / "reports").glob("*.md"))
        if not reports:
            raise SystemExit("No report provided and no Markdown reports found in sources/reports/.")
        p = reports[0]
    if must_exist and not p.exists():
        raise SystemExit(f"Missing report: {p}")
    return p


def manifest_path(root: Path) -> Path:
    return root / "knowledge" / "paper_ingestion_manifest.yaml"


def synthesis_manifest_path(root: Path) -> Path:
    return root / "knowledge" / "research_synthesis_manifest.yaml"


def lecture_manifest_path(root: Path) -> Path:
    return root / "sources" / "lecture-series" / "lecture_manifest.yaml"


def opencode_path() -> Path:
    return PROJECT_ROOT / "opencode.json"


def markitdown_venv_cli() -> Path:
    bin_dir = "Scripts" if os.name == "nt" else "bin"
    exe = "markitdown.exe" if os.name == "nt" else "markitdown"
    return PROJECT_VENV / bin_dir / exe


def markitdown_cli() -> str | None:
    venv_cli = markitdown_venv_cli()
    if venv_cli.exists():
        return str(venv_cli)
    return shutil.which("markitdown")


def markitdown_python_importable() -> bool:
    return importlib.util.find_spec("markitdown") is not None


def markitdown_mcp_configured() -> bool:
    config = opencode_path()
    if not config.exists():
        return False
    try:
        data = json.loads(config.read_text(encoding="utf-8"))
    except Exception:
        return False
    mcp = data.get("mcp") if isinstance(data, dict) else None
    return isinstance(mcp, dict) and isinstance(mcp.get("markitdown"), dict)


def cmd_doctor(args: argparse.Namespace) -> None:
    agent_wiki = discover_agent_wiki(args.agent_wiki_root)
    md_cli = markitdown_cli()
    checks = {
        "project_root": str(PROJECT_ROOT),
        "framework_root": str(FRAMEWORK_ROOT),
        "python": sys.version.split()[0],
        "pyyaml": yaml is not None,
        "studies_root_exists": DEFAULT_STUDIES_ROOT.exists(),
        "markitdown_declared_dependency": MARKITDOWN_DEPENDENCY,
        "markitdown_python_import": markitdown_python_importable(),
        "markitdown_cli": bool(md_cli),
        "markitdown_cli_path": md_cli,
        "markitdown_mcp_configured": markitdown_mcp_configured(),
        "uvx_available": shutil.which("uvx") is not None,
        "agent_wiki_root": str(agent_wiki) if agent_wiki else None,
        "agent_wiki_scan_changes": bool(agent_wiki and (agent_wiki / "scripts" / "wiki" / "scan_changes.py").exists()),
    }
    if args.json:
        print(json.dumps(checks, indent=2, ensure_ascii=False))
        return
    print("Agentic Learning doctor")
    for key, value in checks.items():
        print(f"- {key}: {value}")
    if not checks["agent_wiki_root"]:
        print("- note: agent-wiki is optional; core learning commands will still work.")
    if not checks["markitdown_cli"] and not checks["markitdown_python_import"]:
        print("- note: run `python agentic-learning/scripts/learning/al.py bootstrap-markitdown` to install native conversion dependencies into .venv.")


def cmd_bootstrap_markitdown(args: argparse.Namespace) -> None:
    if args.check:
        print(json.dumps({"markitdown_python_import": markitdown_python_importable(), "markitdown_cli": markitdown_cli(), "venv_cli": str(markitdown_venv_cli()), "mcp_configured": markitdown_mcp_configured()}, indent=2))
        return
    if args.dry_run:
        print(f"Would create/update virtual environment: {PROJECT_VENV}")
        print(f"Would install project dependencies including {MARKITDOWN_DEPENDENCY}")
        return
    import venv

    PROJECT_VENV.parent.mkdir(parents=True, exist_ok=True)
    venv.EnvBuilder(with_pip=True, clear=False).create(PROJECT_VENV)
    python_exe = PROJECT_VENV / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    subprocess.run([str(python_exe), "-m", "pip", "install", "--upgrade", "pip"], check=True)
    subprocess.run([str(python_exe), "-m", "pip", "install", "-e", ".[conversion]"], cwd=PROJECT_ROOT, check=True)
    print(f"Bootstrapped MarkItDown in {rel(PROJECT_VENV)}")
    print(f"MarkItDown CLI: {markitdown_cli() or markitdown_venv_cli()}")


def cmd_new_study(args: argparse.Namespace) -> None:
    root = study_root(args, must_exist=False)
    root.mkdir(parents=True, exist_ok=True)
    ensure_study_dirs(root)
    title = args.title or args.study.replace("-", " ").title()
    data = {
        "schema_version": 1,
        "slug": root.name,
        "title": title,
        "status": "created",
        "created_at": now_iso(),
        "privacy": "private-by-default",
        "paths": {
            "reports": "sources/reports",
            "papers": "sources/papers",
            "lecture_series": "sources/lecture-series",
            "knowledge": "knowledge",
            "results": "results",
        },
    }
    dump_yaml(root / "study.yaml", data)
    for directory in ["sources/reports", "sources/papers", "sources/lecture-series", "knowledge", "results"]:
        (root / directory / ".gitkeep").write_text("", encoding="utf-8")
    readme = frontmatter({"kind": "study_index", "status": "created", "title": title})
    readme += f"# {title}\n\nPlace the source research report in `sources/reports/`, then run the Agentic Learning ingestion workflow.\n"
    (root / "README.md").write_text(readme, encoding="utf-8")
    print(f"Created study workspace: {rel(root)}")


def extract_reference_lines(text: str) -> list[str]:
    lines = text.splitlines()
    start = 0
    for index, line in enumerate(lines):
        if re.match(r"^#{1,3}\s+(references|bibliography|works cited)\s*$", line.strip(), re.I):
            start = index + 1
            break
    candidates: list[str] = []
    for line in lines[start:]:
        if REF_LINE_RE.match(line):
            candidates.append(line.strip())
    return candidates


def cmd_extract_refs(args: argparse.Namespace) -> None:
    root = study_root(args)
    report = report_path(root, getattr(args, "report", None) or getattr(args, "report_arg", None))
    text = report.read_text(encoding="utf-8", errors="replace")
    lines = extract_reference_lines(text)
    refs: list[dict[str, Any]] = []
    if lines:
        for fallback_index, line in enumerate(lines, start=1):
            match = REF_LINE_RE.match(line)
            assert match is not None
            number = int(match.group(1) or match.group(2) or fallback_index)
            body = match.group(3).strip()
            refs.append(reference_record(number, body, report))
    else:
        seen: set[str] = set()
        snippets = list(dict.fromkeys(DOI_RE.findall(text) + ARXIV_RE.findall(text) + URL_RE.findall(text)))
        for index, value in enumerate(snippets, start=1):
            if value in seen:
                continue
            seen.add(value)
            refs.append(reference_record(index, value, report))
    data = {
        "schema_version": 1,
        "study": root.name,
        "source_report": rel(report),
        "created_at": now_iso(),
        "refs": refs,
    }
    dump_yaml(manifest_path(root), data)
    print(f"Extracted {len(refs)} reference candidates into {rel(manifest_path(root))}")


def cmd_ingest_report(args: argparse.Namespace) -> None:
    cmd_extract_refs(args)
    cmd_manual_list(args)
    args.show_refs = True
    cmd_paper_status(args)


def reference_record(number: int, body: str, report: Path) -> dict[str, Any]:
    doi_match = DOI_RE.search(body)
    arxiv_match = ARXIV_RE.search(body)
    urls = URL_RE.findall(body)
    title = body
    title = DOI_RE.sub("", title)
    title = ARXIV_RE.sub("", title)
    title = URL_RE.sub("", title)
    title = re.sub(r"\bdoi\s*:\s*", "", title, flags=re.I)
    title = re.sub(r"\s+", " ", title).strip(" .,-")
    return {
        "ref_number": number,
        "status": "extracted",
        "title": trim(title, 220) or f"Reference {number}",
        "citation_raw": body,
        "doi": doi_match.group(0) if doi_match else None,
        "arxiv": arxiv_match.group(1) if arxiv_match else None,
        "urls": urls,
        "source_report": rel(report),
        "md_path": None,
        "notes": None,
    }


def cmd_paper_status(args: argparse.Namespace) -> None:
    root = study_root(args)
    data = load_yaml(manifest_path(root))
    refs = [ref for ref in data.get("refs") or [] if isinstance(ref, dict)]
    counts = Counter(str(ref.get("status") or "unknown") for ref in refs)
    print(f"Paper manifest: {rel(manifest_path(root))}")
    print(f"References: {len(refs)}")
    for status, count in sorted(counts.items()):
        print(f"  {status}: {count}")
    if args.show_refs:
        for ref in refs:
            print(f"[{ref.get('ref_number')}] {ref.get('status')}: {ref.get('title')}")


def cmd_manual_list(args: argparse.Namespace) -> None:
    root = study_root(args)
    data = load_yaml(manifest_path(root))
    refs = [ref for ref in data.get("refs") or [] if isinstance(ref, dict)]
    lines = [
        "# Manual Paper Checklist",
        "",
        "Use this checklist for papers that require manual download or conversion.",
        "Place PDFs outside version control, preferably in `.paper-inbox/` within the study workspace.",
        "",
    ]
    for ref in refs:
        if ref.get("status") == "converted" and ref.get("md_path"):
            continue
        lines.extend(
            [
                f"## [{ref.get('ref_number')}] {ref.get('title')}",
                "",
                f"- DOI: {ref.get('doi') or 'unknown'}",
                f"- arXiv: {ref.get('arxiv') or 'unknown'}",
                f"- URLs: {', '.join(ref.get('urls') or []) or 'unknown'}",
                f"- Raw citation: {ref.get('citation_raw') or 'unknown'}",
                "- Manual action: download or locate an accessible source, then run `convert-paper` to convert with MarkItDown and register the Markdown.",
                "",
            ]
        )
    out = root / "sources" / "papers" / "MANUAL_DOWNLOADS.md"
    out.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
    print(f"Wrote manual checklist: {rel(out)}")


def cmd_mark_converted(args: argparse.Namespace) -> None:
    root = study_root(args)
    md_path = Path(args.md_path)
    if not md_path.is_absolute():
        md_path = (PROJECT_ROOT / md_path).resolve()
    if not md_path.exists():
        raise SystemExit(f"Missing Markdown conversion: {md_path}")
    register_converted_markdown(root, args.ref, md_path, conversion_tool="manual")
    print(f"Registered converted Markdown for ref {args.ref}: {rel(md_path)}")


def register_converted_markdown(root: Path, ref_number: int, md_path: Path, *, conversion_tool: str) -> None:
    data = load_yaml(manifest_path(root))
    found = False
    for ref in data.get("refs") or []:
        if isinstance(ref, dict) and int(ref.get("ref_number")) == ref_number:
            ref["status"] = "converted"
            ref["md_path"] = rel(md_path)
            ref["converted_at"] = now_iso()
            ref["conversion_tool"] = conversion_tool
            found = True
            break
    if not found:
        raise SystemExit(f"Reference not found: {ref_number}")
    dump_yaml(manifest_path(root), data)


def convert_with_markitdown(input_path: Path, output_path: Path, *, allow_uvx: bool) -> str:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    if markitdown_python_importable():
        from markitdown import MarkItDown  # type: ignore

        result = MarkItDown().convert(str(input_path))
        text = str(getattr(result, "text_content", result))
        output_path.write_text(text.rstrip() + "\n", encoding="utf-8")
        return "markitdown-python"
    cli = markitdown_cli()
    if cli:
        subprocess.run([cli, str(input_path), "-o", str(output_path)], check=True)
        return "markitdown-cli"
    if allow_uvx and shutil.which("uvx"):
        subprocess.run(["uvx", "markitdown", str(input_path), "-o", str(output_path)], check=True)
        return "uvx-markitdown"
    raise SystemExit("MarkItDown is configured but not installed. Run `python agentic-learning/scripts/learning/al.py bootstrap-markitdown`, or pass --allow-uvx to convert-paper.")


def cmd_convert_paper(args: argparse.Namespace) -> None:
    root = study_root(args)
    source = Path(args.input)
    if not source.is_absolute():
        source = (PROJECT_ROOT / source).resolve()
    if not source.exists():
        raise SystemExit(f"Missing input file: {source}")
    if args.output:
        output = Path(args.output)
        if not output.is_absolute():
            output = (PROJECT_ROOT / output).resolve()
    else:
        output = root / "sources" / "papers" / f"ref_{args.ref:03d}" / "source.md"
    tool = convert_with_markitdown(source, output, allow_uvx=args.allow_uvx)
    raw = output.read_text(encoding="utf-8", errors="replace")
    if not raw.startswith("---\n"):
        wrapped = frontmatter({"kind": "converted_source", "status": "converted", "ref_number": args.ref, "study": root.name, "conversion_tool": tool, "source_file": source.name, "converted_at": now_iso()})
        wrapped += "# Converted Source\n\n" + raw.lstrip()
        output.write_text(wrapped, encoding="utf-8")
    register_converted_markdown(root, args.ref, output, conversion_tool=tool)
    print(f"Converted ref {args.ref} with {tool}: {rel(output)}")


def cmd_synthesis_pack(args: argparse.Namespace) -> None:
    root = study_root(args)
    manifest = load_yaml(manifest_path(root))
    report = report_path(root, args.report or manifest.get("source_report"), must_exist=False)
    title = study_manifest(root).get("title") or root.name
    refs = [ref for ref in manifest.get("refs") or [] if isinstance(ref, dict)]
    out = Path(args.output) if args.output else root / "sources" / "reports" / "synthesis_pack.md"
    if not out.is_absolute():
        out = (PROJECT_ROOT / out).resolve()
    lines = [
        frontmatter({"kind": "synthesis_pack", "status": "generated", "study": root.name, "generated_at": now_iso()}).rstrip(),
        f"# Synthesis Pack: {title}",
        "",
        "This pack is mechanically generated. Use it to write a source-grounded study guide; do not treat it as final synthesis.",
        "",
        "## Source Report",
        "",
        f"- Report: `{rel(report)}`",
        "",
        "## Reference Inventory",
        "",
    ]
    for ref in refs:
        lines.extend(
            [
                f"### [{ref.get('ref_number')}] {ref.get('title')}",
                "",
                f"- Status: `{ref.get('status')}`",
                f"- DOI: {ref.get('doi') or 'unknown'}",
                f"- arXiv: {ref.get('arxiv') or 'unknown'}",
                f"- Local Markdown: `{ref.get('md_path') or ''}`",
                f"- Citation: {ref.get('citation_raw') or 'not recorded'}",
                "",
            ]
        )
    out.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
    dump_yaml(synthesis_manifest_path(root), {"schema_version": 1, "study": root.name, "synthesis_pack": rel(out), "updated_at": now_iso()})
    print(f"Wrote synthesis pack: {rel(out)}")


def cmd_synthesis_validate(args: argparse.Namespace) -> None:
    root = study_root(args)
    guide = Path(args.guide) if args.guide else root / "sources" / "reports" / "study_guide.md"
    if not guide.is_absolute():
        guide = (PROJECT_ROOT / guide).resolve()
    errors: list[str] = []
    warnings: list[str] = []
    if not guide.exists():
        errors.append(f"Missing guide: {rel(guide)}")
    else:
        text = guide.read_text(encoding="utf-8", errors="replace")
        if not re.search(r"^#\s+", text, re.M):
            errors.append("Guide missing H1 title.")
        if not LECTURE_RE.search(text):
            warnings.append("Guide has no `Lecture N: Title` headings; lecture scaffold will require --count placeholders.")
        if args.strict and not re.search(r"\[\d{1,3}\]", text):
            errors.append("Strict guide validation expected citation markers like [1].")
    for warning in warnings:
        print(f"WARNING: {warning}")
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        raise SystemExit(1)
    print(f"Study guide validation passed: {rel(guide)}")


def parse_lectures_from_guide(path: Path, *, fallback_count: int = 0) -> list[dict[str, Any]]:
    lectures: list[dict[str, Any]] = []
    if path.exists():
        text = path.read_text(encoding="utf-8", errors="replace")
        for match in LECTURE_RE.finditer(text):
            number = int(match.group(1))
            title = match.group(2).strip()
            lectures.append({"number": number, "id": f"lecture-{number:02d}", "title": title, "slug": f"lecture-{number:02d}-{slugify(title)}"})
    if not lectures and fallback_count:
        for number in range(1, fallback_count + 1):
            title = f"Lecture {number:02d}"
            lectures.append({"number": number, "id": f"lecture-{number:02d}", "title": title, "slug": f"lecture-{number:02d}"})
    if not lectures:
        raise SystemExit("No lecture headings found. Add `### Lecture N: Title` headings or pass --count.")
    return lectures


def study_log_text(lecture: dict[str, Any]) -> str:
    return frontmatter({"kind": "study_log", "schema_version": 1, "lecture_id": lecture["id"], "lecture_number": lecture["number"], "append_only": True, "status": "empty"}) + """# Study Log

Append learner questions and study-guide answers here. Use consolidation events to record which entries were integrated into `Lecture.md`.

## Entries

No entries yet.

## Consolidation Events

No consolidation events yet.
"""


def lecture_text(study: dict[str, Any], lecture: dict[str, Any]) -> str:
    return frontmatter({"kind": "lecture", "status": "scaffolded", "lecture_id": lecture["id"], "lecture_number": lecture["number"], "title": lecture["title"], "study": study.get("slug")}) + f"""# Lecture {lecture['number']:02d}: {lecture['title']}

## Narrative Position

TODO: Explain where this lecture sits in the study sequence.

## Learning Objectives

TODO: Add measurable objectives.

## Core Intuition

TODO: Teach the key idea with citations.

## Formal Setup

TODO: Define notation, assumptions, and scope.

## Key Equations Or Artifacts

TODO: Present source-grounded equations, diagrams, algorithms, or conceptual artifacts.

## Worked Example

TODO: Build one concrete example.

## Visual Explanations

TODO: Add original diagrams or cite copied figure provenance in `sources.yaml`.

## Common Misconceptions

TODO: Add misconceptions and corrections.

## Retrieval Practice

TODO: Add short questions and answers.

## Exercises

TODO: Add exercises with expected reasoning.

## Bridge To Next Lecture

TODO: Preview the next lecture.
"""


def verifier_text(lecture: dict[str, Any]) -> str:
    return frontmatter({"kind": "verifier_report", "status": "not_started", "lecture_id": lecture["id"], "lecture_number": lecture["number"], "verdict": "not_started"}) + """# Verifier Report

## Verdict

not_started

## Findings

No verification has been run yet.
"""


def cmd_lecture_scaffold(args: argparse.Namespace) -> None:
    root = study_root(args)
    guide = Path(args.guide) if args.guide else root / "sources" / "reports" / "study_guide.md"
    if not guide.is_absolute():
        guide = (PROJECT_ROOT / guide).resolve()
    lectures = parse_lectures_from_guide(guide, fallback_count=args.count)
    series = root / "sources" / "lecture-series"
    series.mkdir(parents=True, exist_ok=True)
    study = study_manifest(root)
    manifest = {"schema_version": 1, "study": root.name, "source_guide": rel(guide), "updated_at": now_iso(), "lectures": []}
    for lecture in lectures:
        folder = series / lecture["slug"]
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "assets").mkdir(exist_ok=True)
        write_if_missing(folder / "Lecture.md", lecture_text(study, lecture), overwrite=args.overwrite)
        write_if_missing(folder / "Study-Log.md", study_log_text(lecture), overwrite=args.overwrite)
        write_if_missing(folder / "Verifier-Report.md", verifier_text(lecture), overwrite=args.overwrite)
        dump_yaml(folder / "sources.yaml", {"lecture_id": lecture["id"], "lecture_number": lecture["number"], "figures": [], "source_notes": []})
        manifest["lectures"].append({**lecture, "status": "scaffolded", "path": rel(folder)})
    dump_yaml(lecture_manifest_path(root), manifest)
    (series / "README.md").write_text(f"# Lecture Series\n\nGenerated for study `{root.name}`. Build and verify one lecture at a time.\n", encoding="utf-8")
    print(f"Scaffolded {len(lectures)} lectures under {rel(series)}")


def write_if_missing(path: Path, text: str, *, overwrite: bool = False) -> None:
    if path.exists() and not overwrite:
        return
    path.write_text(text, encoding="utf-8")


def resolve_lecture(root: Path, lecture_arg: str | int | None) -> dict[str, Any]:
    data = load_yaml(lecture_manifest_path(root))
    lectures = [item for item in data.get("lectures") or [] if isinstance(item, dict)]
    if not lectures:
        raise SystemExit("No lecture manifest found. Run lecture-scaffold first.")
    if lecture_arg is None:
        return lectures[0]
    value = str(lecture_arg)
    for item in lectures:
        if value in {str(item.get("number")), item.get("id"), item.get("slug")}:
            return item
    raise SystemExit(f"Lecture not found: {value}")


def cmd_lecture_validate(args: argparse.Namespace) -> None:
    root = study_root(args)
    errors: list[str] = []
    manifest = load_yaml(lecture_manifest_path(root))
    lectures = [item for item in manifest.get("lectures") or [] if isinstance(item, dict)]
    if args.lecture:
        lectures = [resolve_lecture(root, args.lecture)]
    for lecture in lectures:
        folder = root / "sources" / "lecture-series" / str(lecture.get("slug"))
        for name in ["Lecture.md", "Study-Log.md", "Verifier-Report.md", "sources.yaml"]:
            if not (folder / name).exists():
                errors.append(f"Missing {name}: {rel(folder)}")
        lecture_text_value = (folder / "Lecture.md").read_text(encoding="utf-8", errors="replace") if (folder / "Lecture.md").exists() else ""
        for heading in ["Learning Objectives", "Core Intuition", "Worked Example", "Exercises"]:
            if f"## {heading}" not in lecture_text_value:
                errors.append(f"Lecture missing section `{heading}`: {rel(folder / 'Lecture.md')}")
        log_text = (folder / "Study-Log.md").read_text(encoding="utf-8", errors="replace") if (folder / "Study-Log.md").exists() else ""
        if "## Entries" not in log_text or "## Consolidation Events" not in log_text:
            errors.append(f"Study log missing append-only block headings: {rel(folder / 'Study-Log.md')}")
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        raise SystemExit(1)
    print(f"Lecture validation passed for {len(lectures)} lecture(s).")


def cmd_study_context(args: argparse.Namespace) -> None:
    root = study_root(args)
    lecture = resolve_lecture(root, args.lecture)
    folder = root / "sources" / "lecture-series" / lecture["slug"]
    print(f"# Study Context: {root.name} / Lecture {int(lecture['number']):02d}: {lecture['title']}\n")
    print(f"- Lecture folder: {rel(folder)}")
    print(f"- Lecture status: {lecture.get('status')}")
    print(f"- Study log: {rel(folder / 'Study-Log.md')}")
    print("\n## Lecture Outline\n")
    text = (folder / "Lecture.md").read_text(encoding="utf-8", errors="replace") if (folder / "Lecture.md").exists() else ""
    for match in HEADING_RE.finditer(parse_frontmatter(text)[1]):
        print("  " * (len(match.group(1)) - 1) + f"- {match.group(2)}")
    print("\n## Study Log Status\n")
    print_study_log_status(folder / "Study-Log.md")


def print_study_log_status(path: Path) -> None:
    if not path.exists():
        print(f"Missing study log: {rel(path)}")
        return
    text = path.read_text(encoding="utf-8", errors="replace")
    entries = re.findall(r"^###\s+(SG-[A-Za-z0-9_-]+)\s*$", text, re.M)
    events = re.findall(r"^###\s+(CONS-[A-Za-z0-9_-]+)\s*$", text, re.M)
    integrated = set()
    for line in text.splitlines():
        if line.lower().startswith("- entries integrated:"):
            integrated.update(STUDY_ID_RE.findall(line))
    pending = [entry for entry in entries if entry not in integrated]
    print(f"Entries: {len(entries)}")
    print(f"Consolidation events: {len(events)}")
    print("Pending consolidation: " + (", ".join(pending) if pending else "none"))


def cmd_study_log_status(args: argparse.Namespace) -> None:
    root = study_root(args)
    lecture = resolve_lecture(root, args.lecture)
    print_study_log_status(root / "sources" / "lecture-series" / lecture["slug"] / "Study-Log.md")


def next_entry_id(text: str, prefix: str) -> str:
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
    base = f"{prefix}-{stamp}"
    if base not in text:
        return base
    index = 2
    while f"{base}-{index}" in text:
        index += 1
    return f"{base}-{index}"


def cmd_study_append(args: argparse.Namespace) -> None:
    root = study_root(args)
    lecture = resolve_lecture(root, args.lecture)
    folder = root / "sources" / "lecture-series" / lecture["slug"]
    log = folder / "Study-Log.md"
    text = log.read_text(encoding="utf-8", errors="replace")
    if args.json_stdin:
        data = json.load(sys.stdin)
    else:
        data = {"question": args.question, "answer": args.answer, "section": args.section, "refs": args.refs, "follow_up": args.follow_up}
    question = str(data.get("question") or "").strip()
    answer = str(data.get("answer") or data.get("response") or "").strip()
    if not question or not answer:
        raise SystemExit("study-append requires non-empty question and answer.")
    entry_id = str(data.get("id") or next_entry_id(text, "SG"))
    block = f"""### {entry_id}
- Timestamp: {data.get('timestamp') or now_iso()}
- Lecture section: {data.get('section') or 'unspecified'}
- Status: {data.get('status') or 'pending-consolidation'}
- Follow-Up Needed: {data.get('follow_up') or 'no'}
- References: {data.get('refs') or data.get('references') or 'none'}

#### Question

{question}

#### Study-Agent Response

{answer}
"""
    text = text.replace("\nNo entries yet.\n\n## Consolidation Events", "\n" + block + "\n## Consolidation Events", 1)
    if block not in text:
        text = text.replace("\n## Consolidation Events", "\n" + block + "\n## Consolidation Events", 1)
    log.write_text(text, encoding="utf-8")
    print(f"Appended {entry_id} to {rel(log)}")


def cmd_study_consolidation_pack(args: argparse.Namespace) -> None:
    root = study_root(args)
    lecture = resolve_lecture(root, args.lecture)
    folder = root / "sources" / "lecture-series" / lecture["slug"]
    print(f"# Consolidation Pack: Lecture {int(lecture['number']):02d}: {lecture['title']}\n")
    print(f"- Lecture: {rel(folder / 'Lecture.md')}")
    print(f"- Study log: {rel(folder / 'Study-Log.md')}\n")
    print_study_log_status(folder / "Study-Log.md")
    print("\nRead pending entries, classify them, edit only this lecture, then record consolidation.")


def cmd_study_record_consolidation(args: argparse.Namespace) -> None:
    root = study_root(args)
    lecture = resolve_lecture(root, args.lecture)
    folder = root / "sources" / "lecture-series" / lecture["slug"]
    log = folder / "Study-Log.md"
    text = log.read_text(encoding="utf-8", errors="replace")
    event_id = next_entry_id(text, "CONS")
    block = f"""### {event_id}
- Timestamp: {now_iso()}
- Entries integrated: {', '.join(args.integrated) or 'none'}
- Entries deferred: {', '.join(args.deferred) or 'none'}
- Lecture sections changed: {', '.join(args.sections) or 'none'}
- Verification: {args.verification}
- Notes: {args.notes or 'none'}
"""
    text = text.replace("\nNo consolidation events yet.\n", "\n", 1).rstrip() + "\n\n" + block
    log.write_text(text, encoding="utf-8")
    data = load_yaml(lecture_manifest_path(root))
    for item in data.get("lectures") or []:
        if isinstance(item, dict) and item.get("id") == lecture.get("id"):
            if item.get("status") == "verified" or args.mark_needs_verification:
                item["status"] = "needs_verification"
            item["last_study_consolidated_at"] = now_iso()
    dump_yaml(lecture_manifest_path(root), data)
    print(f"Recorded consolidation {event_id}")


def discover_agent_wiki(value: str | None = None) -> Path | None:
    candidates = []
    if value:
        candidates.append(Path(value))
    if os.environ.get("AGENT_WIKI_ROOT"):
        candidates.append(Path(os.environ["AGENT_WIKI_ROOT"]))
    candidates.extend([PROJECT_ROOT / "agent-wiki", PROJECT_ROOT.parent / "agent-wiki"])
    for candidate in candidates:
        candidate = candidate.expanduser().resolve()
        if (candidate / "scripts" / "wiki").exists():
            return candidate
    return None


def cmd_wiki_sync(args: argparse.Namespace) -> None:
    root = study_root(args)
    agent_wiki = discover_agent_wiki(args.agent_wiki_root)
    evidence = [root / "study.yaml"]
    for maybe in [manifest_path(root), synthesis_manifest_path(root), lecture_manifest_path(root)]:
        if maybe.exists():
            evidence.append(maybe)
    summary = args.summary or f"Agentic Learning study update: {root.name}"
    if agent_wiki and (agent_wiki / "scripts" / "wiki" / "scan_changes.py").exists() and not args.queue_only:
        cmd = [
            sys.executable,
            str(agent_wiki / "scripts" / "wiki" / "scan_changes.py"),
            "--project-root",
            str(PROJECT_ROOT),
            "--truth-impact",
            args.truth_impact,
            "--summary",
            summary,
        ]
        for item in evidence:
            cmd.extend(["--evidence", rel(item)])
        if args.dry_run:
            print("Dry run command:")
            print(" ".join(cmd))
            return
        subprocess.run(cmd, check=True)
        return
    SYNC_QUEUE.parent.mkdir(parents=True, exist_ok=True)
    record = {"timestamp": now_iso(), "study": root.name, "summary": summary, "truth_impact": args.truth_impact, "evidence": [rel(item) for item in evidence], "reason": "agent-wiki unavailable or queue-only"}
    with SYNC_QUEUE.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(record, ensure_ascii=False) + "\n")
    print(f"Queued agent-wiki sync record: {rel(SYNC_QUEUE)}")


def cmd_privacy_scan(args: argparse.Namespace) -> None:
    root = Path(args.root)
    if not root.is_absolute():
        root = (PROJECT_ROOT / root).resolve()
    terms = [term.lower() for term in args.term]
    if not terms:
        terms = ["private_corpus_marker", "do_not_publish_marker"]
    ignored_parts = {".git", "__pycache__", ".pytest_cache", ".venv", "venv", "node_modules", "_build"}
    ignored_suffixes = {
        ".pdf",
        ".png",
        ".jpg",
        ".jpeg",
        ".gif",
        ".svg",
        ".ico",
        ".eot",
        ".ttf",
        ".woff",
        ".woff2",
        ".map",
    }
    hits: list[str] = []
    for path in root.rglob("*"):
        if path.is_dir() or any(part in ignored_parts for part in path.parts):
            continue
        if path.suffix.lower() in ignored_suffixes:
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="ignore").lower()
        except Exception:
            continue
        for term in terms:
            if term and term in text:
                hits.append(f"{rel(path)}: {term}")
    if hits:
        for hit in hits:
            print(f"PRIVACY HIT: {hit}", file=sys.stderr)
        raise SystemExit(1)
    print(f"Privacy scan passed for {rel(root)}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Agentic Learning support CLI")
    parser.add_argument("--agent-wiki-root", help="Optional agent-wiki root for commands that inspect integration state.")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("doctor")
    p.add_argument("--agent-wiki-root")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=cmd_doctor)

    p = sub.add_parser("bootstrap-markitdown")
    p.add_argument("--check", action="store_true", help="Only print MarkItDown availability/configuration status.")
    p.add_argument("--dry-run", action="store_true", help="Show the bootstrap actions without installing dependencies.")
    p.set_defaults(func=cmd_bootstrap_markitdown)

    p = sub.add_parser("new-study")
    p.add_argument("study")
    p.add_argument("--study-root")
    p.add_argument("--title")
    p.set_defaults(func=cmd_new_study)

    p = sub.add_parser("ingest-report")
    p.add_argument("study")
    p.add_argument("report_arg", nargs="?")
    p.add_argument("--study-root")
    p.add_argument("--report")
    p.set_defaults(func=cmd_ingest_report)

    for name, func in [
        ("extract-refs", cmd_extract_refs),
        ("paper-status", cmd_paper_status),
        ("manual-list", cmd_manual_list),
        ("synthesis-pack", cmd_synthesis_pack),
        ("synthesis-validate", cmd_synthesis_validate),
        ("lecture-scaffold", cmd_lecture_scaffold),
        ("lecture-validate", cmd_lecture_validate),
        ("study-context", cmd_study_context),
        ("study-log-status", cmd_study_log_status),
        ("study-append", cmd_study_append),
        ("study-consolidation-pack", cmd_study_consolidation_pack),
        ("study-record-consolidation", cmd_study_record_consolidation),
        ("wiki-sync", cmd_wiki_sync),
    ]:
        p = sub.add_parser(name)
        p.add_argument("study")
        p.add_argument("--study-root")
        if name == "extract-refs":
            p.add_argument("report_arg", nargs="?")
            p.add_argument("--report")
        elif name == "paper-status":
            p.add_argument("--show-refs", action="store_true")
        elif name == "synthesis-pack":
            p.add_argument("--report")
            p.add_argument("--output")
        elif name == "synthesis-validate":
            p.add_argument("--guide")
            p.add_argument("--strict", action="store_true")
        elif name == "lecture-scaffold":
            p.add_argument("--guide")
            p.add_argument("--count", type=int, default=0)
            p.add_argument("--overwrite", action="store_true")
        elif name == "lecture-validate":
            p.add_argument("lecture", nargs="?")
        elif name in {"study-context", "study-log-status", "study-append", "study-consolidation-pack", "study-record-consolidation"}:
            p.add_argument("lecture", nargs="?")
            if name == "study-append":
                p.add_argument("--json-stdin", action="store_true")
                p.add_argument("--question", default="")
                p.add_argument("--answer", default="")
                p.add_argument("--section", default="unspecified")
                p.add_argument("--refs", default="none")
                p.add_argument("--follow-up", default="no")
            if name == "study-record-consolidation":
                p.add_argument("--integrated", action="append", default=[])
                p.add_argument("--deferred", action="append", default=[])
                p.add_argument("--sections", action="append", default=[])
                p.add_argument("--verification", default="requires verifier review")
                p.add_argument("--notes", default="")
                p.add_argument("--mark-needs-verification", action="store_true")
        elif name == "wiki-sync":
            p.add_argument("--agent-wiki-root")
            p.add_argument("--summary")
            p.add_argument("--truth-impact", choices=["yes", "no", "unknown"], default="unknown")
            p.add_argument("--dry-run", action="store_true")
            p.add_argument("--queue-only", action="store_true")
        p.set_defaults(func=func)

    p = sub.add_parser("mark-converted")
    p.add_argument("study")
    p.add_argument("--study-root")
    p.add_argument("--ref", type=int, required=True)
    p.add_argument("--md-path", required=True)
    p.set_defaults(func=cmd_mark_converted)

    p = sub.add_parser("convert-paper")
    p.add_argument("study")
    p.add_argument("--study-root")
    p.add_argument("--ref", type=int, required=True)
    p.add_argument("--input", required=True, help="PDF, document, or other MarkItDown-supported input path.")
    p.add_argument("--output", help="Output Markdown path. Defaults to sources/papers/ref_NNN/source.md.")
    p.add_argument("--allow-uvx", action="store_true", help="Allow `uvx markitdown` fallback when native MarkItDown is not installed.")
    p.set_defaults(func=cmd_convert_paper)

    p = sub.add_parser("privacy-scan")
    p.add_argument("--root", default=".")
    p.add_argument("--term", action="append", default=[])
    p.set_defaults(func=cmd_privacy_scan)
    return parser


def main(argv: list[str] | None = None) -> None:
    parser = build_parser()
    args = parser.parse_args(argv)
    args.func(args)


if __name__ == "__main__":
    main()
