#!/usr/bin/env python3
"""Generate tool adapters from protocol/tbyb.md (stdlib only).

The canonical file marks generated blocks with HTML comments:
    <!-- BEGIN GENERATED:starter --> ... <!-- END GENERATED:starter -->
    <!-- BEGIN GENERATED:full -->    ... <!-- END GENERATED:full -->
Adaptors ship the Starter edition by default (per launch spec). To use
the Full edition, append the full block to any adapter by hand — or
better: propose it as a MINOR change here and regenerate.

Generated files start with a provenance header containing a short
content hash of the canonical file.
"""
from __future__ import annotations

import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CANONICAL = ROOT / "protocol" / "tbyb.md"

# output path -> (block name, header style)
ADAPTERS = {
    "AGENTS.md": ("starter", "html"),
    "CLAUDE.md": ("starter", "html"),
    ".cursor/rules/tbyb.mdc": ("starter", "html"),
    ".windsurf/rules/tbyb.md": ("starter", "html"),
    "opencode/tbyb.md": ("starter", "html"),
    "system-prompt.txt": ("starter", "plain"),
}


def extract_block(text: str, name: str) -> str:
    pattern = re.compile(
        rf"<!-- BEGIN GENERATED:{re.escape(name)} -->\n(.*?)<!-- END GENERATED:{re.escape(name)} -->",
        re.DOTALL,
    )
    m = pattern.search(text)
    if not m:
        raise ValueError(f"missing GENERATED:{name} block in {CANONICAL}")
    return m.group(1).strip() + "\n"


def short_hash(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]


def header(style: str, digest: str) -> str:
    line = f"Generated from protocol/tbyb.md at {digest}. Do not edit by hand."
    if style == "html":
        return f"<!-- {line} -->\n\n"
    return f"# {line}\n\n"


def render_all() -> dict[str, str]:
    text = CANONICAL.read_text(encoding="utf-8")
    digest = short_hash(text)
    blocks = {name: extract_block(text, name) for name in ("starter", "full")}
    out: dict[str, str] = {}
    for relpath, (block, style) in ADAPTERS.items():
        out[relpath] = header(style, digest) + blocks[block]
    return out


def main() -> int:
    rendered = render_all()
    for relpath, content in rendered.items():
        target = ROOT / relpath
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8", newline="\n")
        print(f"wrote {relpath}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
