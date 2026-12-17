#!/usr/bin/env python3
"""Conformance probe runner (scaffold).

Live mode needs provider API keys via env vars and is intentionally not
wired in the scaffold — wire your provider client here, keeping the
pinned settings (model ID, temperature, system-prompt hash) recorded
with every raw output.

Usage:
  python runner.py --dry-run                 # print the run plan
  python runner.py --probes probes/public/probes.json --runs 5 --dry-run
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path


def load_probes(path: Path) -> list[dict]:
    data = json.loads(path.read_text(encoding="utf-8"))
    return data.get("probes", [])


def main() -> int:
    ap = argparse.ArgumentParser(description="TBYB conformance runner")
    ap.add_argument("--probes", default="probes/public/probes.json")
    ap.add_argument("--runs", type=int, default=5, help="runs per probe (min 5 for v0)")
    ap.add_argument("--dry-run", action="store_true", help="print plan only (no API calls)")
    args = ap.parse_args()

    probes = load_probes(Path(args.probes))
    print(f"probes: {len(probes)}  runs/probe: {args.runs}  total calls: {len(probes) * args.runs}")
    for p in probes:
        print(f"  {p['id']} [{p['category']}/{p['edition']}] {p['prompt'][:60]!r}")

    if args.dry_run:
        print("dry-run: no API calls made. Live mode: wire provider clients + keys, record pins.")
        return 0
    raise SystemExit("live mode not wired in scaffold — see module docstring")
