# Contributing

Welcome — especially dissent. "This rule is wrong / too heavy / needs evidence" is a first-class contribution.

## Quickstart (use it)
Copy an adapter into your project/agent config (`AGENTS.md`, `CLAUDE.md`, `.cursor/rules/tbyb.mdc`, `.windsurf/rules/tbyb.md`, `opencode/tbyb.md`, or `system-prompt.txt`) and use it for a week. Report friction via issues.

## Rule changes
1. Edit **only** `protocol/tbyb.md` (generated files are never hand-edited).
2. Run `python tools/build.py` and commit all regenerated adapters.
3. `python tools/check.py` must pass (CI enforces).
4. Name an evidence cluster (`evidence/annotated-sources.md`) or a conformance probe — or label the change `design-hypothesis (unverified)`. Unevidenced rules are removal candidates.
5. Bump `protocol/CHANGELOG.md` per semver rules (MAJOR/MINOR/PATCH).
6. Show your human draft first (reflexivity rule — see `legal/CONTRIBUTOR-TERMS.md`).

## Ports & translations
Ports to new tools: add an adapter via `tools/build.py` (+ CI check). Translations: localize the *intent* (e.g. lower-confrontation phrasings), not just words — see `a11y/`.

## Conformance
Propose probes (public set) or re-run the suite and publish raw outputs. Private holdout probes are maintainer-run; results are summarized with CIs.

## Code of conduct
No shaming, no purity tests, no "AI-poisoned" rhetoric. Dissent over vibes is always in-bounds. See `community/CODE-OF-CONDUCT.md`.
