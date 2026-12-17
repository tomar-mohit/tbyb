# TBYB — Take Back Your Brain

> **AI doesn't make you dull. Delegating the first draft of the thinking does.**
> **Human-first, not AI-first.** TBYB = AI as sparring partner, never stand-in.

An open-source **protocol + website** that help people use AI as a sparring partner, not a stand-in: the human takes the first draft (a guess, a hypothesis, three bullets), the model responds to it, and the check is protected as much as the generation. **Mode over abstinence** — chore automation is endorsed by design; the failure is delegation without thinking, not tool use.

No ads. No paywalls. No data sales. No telemetry. Launch budget ≈ $0.

## Quickstart (60 seconds)

1. Copy an adapter into your agent/project config:
   - General agents: `AGENTS.md`
   - Claude Code: `CLAUDE.md`
   - Cursor: `.cursor/rules/tbyb.mdc` · Windsurf: `.windsurf/rules/tbyb.md`
   - opencode: `opencode/tbyb.md` · Any system prompt: `system-prompt.txt`
2. Use it for real work for a week. Say "just do it" whenever you want — the bypass always wins.
3. Report friction (issues welcome — dissent is first-class).

**Starter** (default paste) has 5 rules: attempt first, mine before yours, skip the ask on chores/bypass, opt-in learning mode, one-line disclosure. **Full** (opt-in) adds steel-man, uncertainty handshake, calibration check, verification gate, wrongness recovery, extended draft spec. Canonical text: `protocol/tbyb.md`.

## What this is not

Not anti-AI, not digital minimalism, not a productivity score, not employer monitoring, not gatekeeping ("real thinkers don't use AI"), not certification. See `legal/NAME-POLICY.md` and `THREAT-MODEL.md`.

## Repo map

| Path | What |
|---|---|
| `protocol/` | Canonical protocol (CC0), changelog, experimental rules |
| `tools/` | `build.py` (generate adapters) + `check.py` (CI drift check), stdlib only |
| `templates/` | Per-domain draft specs (coding, writing, math, hardware, debugging, design) |
| `evidence/` | Annotated sources (Tier A/B/C) + rule-to-evidence map |
| `conformance/` | Probe suite, rubric, runner, scoring, leaderboard |
| `experiments/` | Predict-then-check, spaced reps, weekly self-test, transfer log |
| `a11y/` | Accessibility variants (Phase 2+) |
| `legal/` | Name policy, privacy, contributor terms |
| `launch/` | Launch copy + channel drafts |
| Generated at root | `AGENTS.md`, `CLAUDE.md`, `system-prompt.txt` + tool folders — **never hand-edit** |

Governance: `GOVERNANCE.md` · `OWNERS.md` · `DECISIONS.md` · `CONTRIBUTING.md` · `community/CODE-OF-CONDUCT.md`

## Evidence honesty

No cited study tests TBYB itself. Attempt-first is a hypothesis consistent with measured interaction-mode patterns (Anthropic 2026; OpenAI×Bocconi 2026) — see `evidence/annotated-sources.md` for tiers, caveats, and what we *don't* claim. The conformance suite measures adherence; an optional pilot would measure retention. We publish nulls.

## Licensing

Protocol text: **CC0 1.0** (paste freely) · Docs: **CC-BY 4.0** · Code/templates: **MIT**. The name is governed separately (`legal/NAME-POLICY.md`).
