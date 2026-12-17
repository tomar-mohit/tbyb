# Decisions

Human draft first, then critique, then merged result (reflexivity rule). Newest first.

## 2026-12 — Launch scaffolding (v3.3 launch edition adopted)
- **Direction:** two tracks — Track A ship now (protocol + site + conformance), Track B optional research (not a gate). Research stop conditions stop a *study claim*, never the project.
- **Name/domain:** project name **Take Back Your Brain (TBYB)**; domain **tbyb.org** (`.org` fits the zero-budget commons). Tagline: "Human-first, not AI-first." Generic-phrase branding ("humanfirst.*") rejected — unownable in search, all core TLDs taken. Collisions noted and accepted: the phrase is a 2024 bestselling book title; "TBYB" also means "Try Before You Buy" — mitigated by always pairing acronym with full name + topical SEO (content keywords, not brand queries).
- **Hosting:** Cloudflare Workers (static assets) + Workers Builds from GitHub; $0. Registrar chosen for portability (nameservers delegable to Cloudflare account; no registrar DNS lock-in).
- **Degradation guard:** stays OUT of Starter; experimental opt-in only, promoted only after a probe + over-elicit pass.
- **Protocol source:** canonical markdown (`protocol/tbyb.md`) + stdlib build script; generated adapters hash-checked in CI.
- **Site repo:** separate repo, same public + ruleset guardrails (public repos get free branch protection on GitHub Free; private repos don't).
- **Repo home (Dec 2026):** launching under the personal account `tomar-mohit` (`tomar-mohit/tbyb`, `tomar-mohit/tbyb-site`); transfer to a `takebackyourbrain` org later if/when a second maintainer joins.

## Lineage
v1 (MT manifesto) → v2 seats (critiques) → v3 consolidation → v3.1 (MVD templates) → v3.2 (canonical + method) → v3.3 launch edition (research gate removed; customization contract; distribution plan).
