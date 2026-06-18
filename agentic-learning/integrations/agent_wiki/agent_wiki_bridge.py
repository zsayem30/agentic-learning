#!/usr/bin/env python3
"""Compatibility wrapper for Agentic Learning's optional agent-wiki bridge."""

from __future__ import annotations

import sys
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[2] / "scripts" / "learning" / "al.py"

if __name__ == "__main__":
    args = [sys.executable, str(SCRIPT), "wiki-sync", *sys.argv[1:]]
    raise SystemExit(__import__("subprocess").run(args).returncode)
