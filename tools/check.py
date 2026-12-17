#!/usr/bin/env python3
"""Verify generated adapters match protocol/tbyb.md. Run in CI.

Usage: python tools/check.py   (exit 0 = in sync, 1 = drift)
Fix drift by running: python tools/build.py
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build  # noqa: E402


def main() -> int:
    rendered = build.render_all()
    drifted = []
    for relpath, expected in rendered.items():
        target = build.ROOT / relpath
        if not target.exists():
            drifted.append(f"{relpath} (missing)")
        elif target.read_text(encoding="utf-8") != expected:
            drifted.append(f"{relpath} (stale)")
    if drifted:
        print("Adapter drift detected:")
        for d in drifted:
            print(f"  - {d}")
        print("Fix: python tools/build.py, then commit the regenerated files.")
        return 1
    print(f"OK: {len(rendered)} adapters in sync with protocol/tbyb.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
