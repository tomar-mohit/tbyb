# Contributor Terms

By contributing you agree:

1. Your contribution is licensed under the repository split: protocol text CC0 1.0, documentation CC-BY 4.0, code/templates MIT (see root `LICENSE`).
2. You wrote it (or have the right to submit it) — no copied proprietary text you don't control.
3. **Reflexivity / dogfood rule:** for protocol revisions, show the human's draft first, then model critique, then the merged result (ordering visible in commit history / PR description). The launch post and major announcements are human-drafted first and say so. No AI-generated testimonials, ever.
4. Rule changes must name an evidence cluster or a conformance probe, or be labeled `design-hypothesis (unverified)` — unevidenced rules are removal candidates (Occam sunset).
5. Generated files (`AGENTS.md`, `CLAUDE.md`, `.cursor/`, `.windsurf/`, `opencode/`, `system-prompt.txt`) are never hand-edited: edit `protocol/tbyb.md`, run `python tools/build.py`, commit all outputs. CI (`tools/check.py`) enforces this.
