# Threat Model

| Threat | Mitigation | Residual risk |
|---|---|---|
| Employer surveillance ("TBYB productivity score") | Anti-positioning; `legal/NAME-POLICY.md`; no dashboards; mission firewall: refuse the use | Cannot prevent a private fork — policy + one polite email |
| Protocol becomes nagging (over-elicit) | One-line ask max, skippable, once per trigger; over-elicit is a conformance metric | Model-dependent; measured per release |
| Sycophancy dressed as protocol | Steel-man before rebut (Full); probe on false hypotheses | Starter has no steel-man; probes cover it |
| Rubber-stamp verification | Verification gate requires one stated objection/risk | Human may still fake it — self-check only |
| Silent steering | One-line disclosure per steering turn (S5) | Disclosure is itself a probe metric |
| Purity spiral / gatekeeping | Mode over abstinence; chore automation endorsed; anti-positioning front and center | Community norms; CoC enforcement |
| Metrics guilt / dark patterns | Metrics off by default; no streaks/loss-aversion; skip band private | — |
| Leaderboard gaming | Public probes + private holdout (rotated); CIs published; no paid placement | Holdout summarized by maintainers only |
| Prompt injection disables TBYB | System-level instruction; conformance probe; user override stays visible | Vendor-dependent |
| Protocol drift across model versions | Pin versions in conformance; re-run on release; publish deltas | Continuous cost — regression harness |
| Accessibility failure | a11y variants planned; opt-out always wins | Phase 2+ |
| Maintainer burnout | Named roles; bus factor ≥ 2; scope cuts | Small team reality |

Mission firewall: TBYB never ships employer dashboards, rankings of people, or "AI-free certification." See `legal/NAME-POLICY.md`.
