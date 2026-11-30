# Actuarial Review Skill (free, MIT)

A pre-review and self-check **skill** that an AI agent can run on an actuarial work product: a workbook, model, code, report, memo, filing or email.
It works through relevant Actuarial Standards of Practice and the Code of Professional Conduct, and hands back prioritized findings,
what looks good, and questions for the author. **Health is the first practice area built out; help extending it to others is very welcome.**

> **It is a pre-review assistant, not a peer review.** A peer reviewer is a qualified, independent actuary. It is not actuarial advice, and it
> is an independent personal project, not endorsed by any actuarial organization. See [NOTICE.md](NOTICE.md).

**Status: v0.1, early.** Health is covered; for other practice areas only the general checks apply. The summaries were drafted with AI assistance
from the standards and have not yet been reviewed by other actuaries, so expect errors. That is why this repository exists: corrections and other
practice areas are very welcome ([CONTRIBUTING.md](CONTRIBUTING.md)).

## Use it
The skill follows the open "Agent Skills" layout (a `SKILL.md` plus reference files), so it works in tools that load such skills (copy
`skills/health-actuarial-review/` into your skills folder). With any other agent, tell it:

> Read `skills/health-actuarial-review/SKILL.md` and follow it to review my workbook. It's a self-check, health, not confidential.

Try it first on [samples/SAMPLE_synthetic_IBNR_estimate_Q2_2026.xlsx](samples/SAMPLE_synthetic_IBNR_estimate_Q2_2026.xlsx) (synthetic, with planted problems).

**Confidentiality:** your AI assistant sees whatever you give it. Use non-confidential or synthetic material and follow your employer's AI policy.

## What it covers (versions each reference was written from are stated inside it)
| Area | Standards |
|---|---|
| Every review | ASOP 1 (introductory), 23 (data quality), 25 (credibility), 41 (actuarial communications), 56 (modeling); Code of Professional Conduct |
| Health claims, reserves and risk adjustment | ASOP 5, 42, 45 |
| Health opinions | ASOP 28 |
| Health rates, filings and certifications | ASOP 8, 49, 50 |
| Rating factors and small employer certification | ASOP 12, 26 |

Not yet covered: other practice areas (pension, P&C, life), LTC, retiree group benefits (ASOP 6), and the Academy's practice notes.

## Also available as a step-by-step workflow
The author also publishes [this review as a step-by-step workflow](https://mcpforx.com/s/BWtHIvEuCK13QRjujdGCJmzHStYt1p8mEaVuXDLYyjE) on MCPforX,
a platform they built, for people who want a record of how a review was run (this needs a free account). You don't need it to use or contribute to
this skill.

## Licence
MIT, see [LICENSE](LICENSE). The standards themselves belong to their publishers (see [NOTICE.md](NOTICE.md)).
