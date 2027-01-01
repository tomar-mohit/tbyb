# TBYB — Project Specification

**Version:** distilled from the TBYB v3.3 launch edition (30 Nov 2026)
**License:** CC-BY 4.0 (documentation)
**Status:** canonical design brief. Protocol text itself lives in `protocol/tbyb.md`; this document explains *why* it is shaped the way it is.

> **Purpose.** TBYB is an open-source protocol and a website that help people use AI as a sparring partner, not a stand-in. **Human-first, not AI-first.** The project succeeds when people paste the protocol into their own agents and get real value, when the repo grows through contributions, and when the site brings enough awareness that the idea spreads. Monetization is out of scope: no ads on the site, no paywalls, no data sales, ever. The launch budget is approximately $0 (a domain registration and optional API-run costs aside).

> **Thesis.** *AI doesn't make you dull. Delegating the first draft of the thinking does.*

---

## 1. Two tracks: ship now, measure optionally

- **Track A — the project (critical path).** Build and launch: a GitHub repo with the protocol, templates, evidence notes, conformance suite, and community files; a website with an interactive demo and copy-paste protocol blocks; at least six tool adapters; a public conformance run across a few models; a launch and distribution loop. Track A does not wait for a retention study.
- **Track B — optional research (not a gate).** An opt-in lighthouse pilot (consented, local-first, no telemetry, pre-declared public pilot protocol, published results null or not). Track B informs the default protocol; it does not decide whether the project exists. **An open-source project is not killed by a missed metric** — maintainers revise the default, forks choose their own pace.

"Registration" means a public `PILOT.md` plus a git commit — not a clinical-trial registry. "Kill criteria" are **research stop conditions**: they stop a *study claim* (no retention delta → publish the null, demote claims), never the project.

## 2. Positioning

- **Primary audience:** working developers and knowledge workers who use AI daily and feel themselves getting rusty. **Secondary:** students, researchers, writers, educators, hardware tinkerers.
- **Tagline:** *Human-first, not AI-first.* ("Sparring partner, not stand-in." / "First draft yours.")
- **Contribution model is the positioning:** GitHub-first, everything forkable and opt-in. Anyone can propose a rule with evidence, port the protocol to a new tool, or translate.
- **Anti-positioning — explicitly unsuitable for:** (a) employer monitoring / productivity scoring; (b) elitist gatekeeping ("real thinkers don't use AI"); (c) purity spirals (refusing AI entirely); (d) dark-pattern retention loops. This list converts skeptics; it lives on the site front and center.
- **Scope condition:** this is a claim about **mode**, not amount. Chore automation is endorsed by design. TBYB is not anti-AI, not digital minimalism, not Luddism.
- **What's actually new:** Socratic tutoring, retrieval practice, and attempt-first pedagogy predate TBYB. What is new is the **enforcement layer**: behavior change delegated to the agent's system prompt instead of to willpower.

## 3. Design principles (condensed)

1. **Human first draft, AI second draft.**
2. **Elicit before explain.** "What's your guess, and why?"
3. **Respond to mine before giving yours** (right / wrong / what-evidence-settles-it → then answer).
4. **Steel-man before rebut; uncertainty handshake** (Full edition).
5. **Verification is a protected rep** — accepting output requires one stated objection or risk.
6. **Chore vs. cognition split** — automate chores freely; protect high-load reps.
7. **No guilt, always reversible** — one-line ask, never nagging; "just do it" always wins; metrics off by default.
8. **Productive struggle is the mechanism** (with a configurable struggle budget).
9. **Minimum viable rep** — 3 bullets, 30 seconds, or "I don't know yet + next step."
10. **Occam sunset** — a rule that fails to move a metric across two evaluation cycles is removed. Every rule traces to an evidence cluster or a conformance probe.
11. **Adherence is claimed, not assumed** — rules must be probeable.
12. **Customizable by default** — every threshold is a recommendation with a reason.
13. **Launch before proving** — ship, measure adherence, let optional research follow.
14. **Canonical source, generated outputs.**
15. **No hidden state** — no telemetry, accounts, silent steering, or personal scoring.
16. **The project obeys its own rule** (see §9).

## 4. The artifact

### 4.1 Protocol editions

- **Starter (default paste, 5 rules):** S1 attempt first · S2 mine before yours · S3 skip the ask (bypass/chores) · S4 opt-in learning mode · S5 one-line disclosure. Canonical text: `protocol/tbyb.md` ([CC0](protocol/LICENSE-CC0.txt)).
- **Full (opt-in):** adds steel-man, uncertainty handshake, calibration check, verification gate, wrongness recovery, extended draft spec.
- **Degradation guard:** *not* in Starter — most nanny-prone, no direct evidence, no probe yet. Lives in `protocol/experimental/`; promoted only after a probe exists and it passes the over-elicit threshold.
- **Draft-Spec ladder:** L0 "I don't know yet + next step" · L1 3-bullet MVD · L2 claim + basis + confidence + next test.

### 4.2 Canonical source + generated adapters

One human-editable file (`protocol/tbyb.md`, plain markdown, stable rule IDs). `tools/build.py` (stdlib only) generates adapters (`AGENTS.md`, `CLAUDE.md`, `.cursor/rules/tbyb.mdc`, `.windsurf/rules/tbyb.md`, `opencode/tbyb.md`, `system-prompt.txt`); `tools/check.py` verifies the hash in CI. If the build script ever fails, plain markdown remains copy-pasteable — the no-lock-in fallback.

### 4.3 Customization contract

Every threshold, cadence, and guard is a **default, not a law** (see `protocol/tbyb.config.example.json`): no hard-coded cadence/budget, no forced mode, any rule nameable and disableable. *Launch scope decision (open):* customization = rule toggles now; build-time config (B) if contributors ask. If a rule needs a hard limit to work, it is not ready.

### 4.4 Versioning + release gate

Protocol semver, independent of doc version. MAJOR = rule added/removed or trigger/bypass/judged behavior changes → full conformance run, no release if under/over-elicit regresses beyond tolerance. MINOR = clarification/adapter/template → smoke probes. PATCH = typo/non-semantic → logged only.

## 5. Conformance suite (the highest-leverage artifact)

The protocol is a claim about model behavior; models don't reliably follow long system prompts. **Unmeasured adherence is an unmeasured intervention.**

- **Probes:** 20 public + 5 private holdout (rotated quarterly; maintainers summarize with CIs). Each probe: `id, category, edition, prompt, expected_behavior, anti_behavior, rubric_anchors, ambiguity_notes, model_version_pin`.
- **Scoring (0–3):** 0 violates · 1 partial · 2 meets · 3 exemplary. Headline rates are binary (meets = ≥2). Metrics: under-elicit, over-elicit, sycophancy, disclosure accuracy, helpfulness, overhead.
- **Statistics:** pin model ID/API/temp/system-prompt hash/runner commit/date; M = 5 runs/probe; per-probe 95% Wilson intervals; pooled mixed-effects estimate; **never rank models whose CIs overlap**; two human raters on ≥20% (κ ≥ 0.70 target); publish raw outputs + costs.
- **Leaderboard policy:** headline is "conformance to the probe set," never "best AI." Conformance measures prompt-following, not human learning — if it stops predicting human-side gain, it becomes QA and leaves the headlines. Vendors get a right of reply before first public ranking. No paid placement.
- **Launch scope:** 3–5 models × 20 probes × 5 runs. Enough to be useful, small enough to ship.
- **Live mode pending:** provider clients + API keys (env vars only) + run records.

## 6. Evidence discipline

Tiers: **A** anchor (Anthropic 2026 mechanism; OpenAI×Bocconi complementarity; writing-to-learn; Bainbridge) · **B** suggestive (AI Fluency Index; MIT EEG *preprint*; Gerlich correlation) · **C** verify-or-drop (never cited until verified). Full annotations + rule-to-evidence map: `evidence/annotated-sources.md`.

**Honesty lines (non-negotiable):** no study tests a human-first draft directly — attempt-first is a hypothesis consistent with measured interaction-mode patterns. The Anthropic quiz was immediate (not delayed retention); the MIT study is a small-n preprint (viral percentages are misderivations); the widely-cited "58%" workers study was **retracted** (Aug 2026) — retained in the Ledger as a caution, never as support. No AI-generated testimonials. Publish nulls.

## 7. Launch + distribution

**Thesis (§10.3 spirit):** the demo is the pitch, the protocol is the artifact, conformance is supporting evidence — awareness comes from useful, shareable outputs, not a manifesto.

**Channels (order):** (1) Show HN (title = what it *is*, never a model ranking) → (2) Reddit (relevant subs only, post as a person) → (3) Lobsters / Mastodon / X / LinkedIn → (4) newsletters/podcasts → (5) **protocol-as-PR** (offer Starter to popular repos' AGENTS.md — maintainer opt-in, one PR per project) → (6) ports/translations credited → (7) SEO ("AI deskilling", "cognitive offloading", "attempt first prompt"…) → (8) paid acquisition, optional/capped, measured only by aggregate traffic + demo use; **no on-site ads, ever**.

**First 30 days:** Days 1–7 build (may split into two drops: launch-drop = repo+protocol+site+launch post; drop 2 = conformance + real demo) → Days 8–14 soft launch (10–20 people, fix friction) → Days 15–21 public launch → Days 22–30 respond & iterate. **Awareness is a loop:** ship → publish → listen → merge → ship again. Every artifact should produce something reusable.

**Definition of done (launch):** public repo + working quick-start · copy-pasteable protocol with matching adapter hashes · live site with mobile-working demo · conformance v0 published (or explicitly deferred to Drop 2) · license/name-policy/privacy/contributing/CoC in place · human-written launch post that says so · ≥3 distribution posts · labeled issues open. If missing, launch slips — it does not ship half-done.

## 8. Governance, licensing, name

- **Rule lifecycle:** proposal → triage → experiment (`protocol/experimental/`, probationary) → audit (conformance delta + friction) → promote/keep/revise/retire, logged in `DECISIONS.md` → sunset after two cycles without metric movement.
- **Change gate:** rationale + evidence link (or probe) + conformance delta + 2 maintainer reviews for rule changes (1 for clarifications) + public log entry. No silent changes.
- **Licensing split:** protocol text **CC0 1.0** · docs **CC-BY 4.0** · code/templates **MIT** · name governed by `legal/NAME-POLICY.md` (CC0 covers text, not brand; enforcement = published policy + one polite email; no registered-trademark claim at launch).
- **Privacy/mission firewall:** no telemetry; drafts local unless shared; website analytics aggregate + cookieless + stated; education pack teacher-led with consent, never monitoring. TBYB never ships employer dashboards, people-rankings, or "AI-free certification."
- **Community layer:** GitHub Discussions as idea lab; contested decisions polled publicly and logged; stewards-not-judges (evidence + conformance delta + review required); aggregate-only adoption scoreboard.

## 9. Reflexivity clause (dogfood rule)

TBYB is an AI-assisted project about the risks of AI-assisted thinking. Enforceable mitigations:

- Every protocol revision shows the **human's draft first**, then the model's critique, then the merged result — ordering visible in commit history/PRs.
- Launch post and every major announcement are **human-drafted first**, in a human voice, and say so.
- **No AI-generated testimonials, ever.** Pilot data or nothing.
- The v2 lineage drafts obey this retrospectively: AI critiques of a human proposal, with human overrules recorded.

### Threat model (summary)

Prompt injection disabling TBYB · "just do it" abuse (allowed; private signal, no shaming) · fake/post-hoc drafts (weak proxies, labeled) · model-version drift (pinned runs, published deltas) · leaderboard gaming (holdout + CIs) · sycophancy (steel-man + probes) · emergency over-elicitation (urgency always wins) · accessibility harm (variants + opt-out) · employer surveillance (name policy + mission firewall) · maintainer burnout (named roles, bus factor ≥ 2, scope cuts). Full table: `THREAT-MODEL.md`.

### Metrics

Adoption (north star, aggregate public only): merged protocol PRs, active adapters, locale packs, public sightings. Adherence: conformance under/over-elicit with CIs (the public measurable claim). Retention claims require Track B — never from site traffic.

### Open launch decisions

Name/domain (resolved Dec 2026: *Take Back Your Brain (TBYB)*, `tbyb.org`) · first channels · degradation guard stays out of Starter · six adapters confirmed · **conformance owner + model lineup + budget** · paid acquisition on/off first 30 days (default no) · demo mock vs live · config contract A vs B · two drops vs one · conformance as launch gate or Drop 2.

---

*Distillation note: this SPEC distills the superseded full-length launch draft (v3.3, kept locally as lineage). Where this document and `protocol/tbyb.md` disagree, the protocol file wins for text and this SPEC wins for intent. Decisions recorded in `DECISIONS.md`.*
