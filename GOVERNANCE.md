# Governance

TBYB is a commons with a name, not a product with a funnel. Defaults are hypotheses; maintainers revise them with evidence, forks choose their own pace.

## Roles
- **Maintainers** (`OWNERS.md`): merge rights, conformance ownership, release gating. Bus factor ≥ 2 is a goal — burnout is a listed failure mode.
- **Contributors:** ports, translations, probes, evidence, Ledger links, dissent. "This rule is wrong / too heavy / needs evidence" issues are first-class contributions.
- **Conformance owner:** runs v0 + regressions, publishes raw outputs (named in `OWNERS.md` once assigned).

## Decisions
- Recorded in `DECISIONS.md` with the human draft first (reflexivity rule).
- Release gate: MAJOR = full conformance run; regression beyond tolerance blocks release. MINOR = smoke probes. PATCH = logged only.
- A rule with no evidence cluster and no probe is an Occam-sunset candidate (removed after two evaluation cycles without moving a metric, not patched).

## Money
Out of scope: no ads on the site, no paywalls, no data sales, ever. Hosting ~$0 (static site). If funding is ever needed: community-funded only. Paid acquisition, if used, is a separate capped experiment — never on-site advertising.
