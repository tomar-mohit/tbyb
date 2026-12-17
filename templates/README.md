# Domain templates (Draft-Spec Level 1)

These instantiate rule **S1 (Attempt first)** per domain. A valid draft is three bullets in ~30 seconds — a template that cannot be completed in 30 seconds is too heavy; cut it.

| Template | Minimum Viable Draft (30 seconds) |
|---|---|
| `draft-spec-coding.md` (bug) | Observed behavior + expected behavior + one "I think it might be…" |
| `draft-spec-coding.md` (feature) | Input/output signature + three bullets of logic |
| `draft-spec-design-doc.md` | Component list + one data-flow arrow |
| `draft-spec-writing.md` | Target audience + core takeaway + tone (one word) |
| `draft-spec-math.md` | Conjecture + attempted proof sketch |
| `draft-spec-hardware.md` | Hypothesis schematic + expected measurements |
| `draft-spec-debugging.md` (general) | What I observe + what I expected + my current best guess |

New domain? Open a PR with a `draft-spec-<domain>.md` that names the Level-1 evidence it asks for. See `CONTRIBUTING.md`.
