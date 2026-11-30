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

## The structured version, on MCPforX
The same review is also published as a step-by-step workflow on [MCPforX](https://mcpforx.com), a platform built by the author of this repository.
It is for when you want to **show someone how a review was run**. You do not need it to use this skill.

| | This skill | MCPforX version |
|---|---|---|
| How your agent gets it | Reads `SKILL.md` and the references it chooses | One step at a time; the next arrives after the previous one is reported |
| Which checks apply | The agent follows the written procedure | Set rules choose the branch, based on values the agent reports |
| Record of the run | Whatever your agent keeps | Signed in: the steps given, when, the route taken and the workflow version, as a report or a read-only link |
| Human sign-off | You ask your agent to stop | Tick *Pause for human review* on a step and the next one is held until you approve it or send it back |
| Feedback | Issues and pull requests here | Rate a run or a step and write down what it should have said |
| Making it yours | Edit the files | Edit your copy in a visual editor (it does not update when the original does) |
| Where it works | Anywhere an agent can read files, including offline | Needs internet, and an agent that can connect over MCP or fetch web pages |
| Speed | Usually quicker | Often slower, because each step is a round trip |
| Price | Free, MIT | Free to try; a free account has monthly limits |

**Try it without an account.** Give your agent this link and ask it to run the review:
<https://mcpforx.com/s/BWtHIvEuCK13QRjujdGCJmzHStYt1p8mEaVuXDLYyjE>. Nothing from your review is saved on MCPforX this way, only anonymous usage counts,
and there is no audit trail.

**To get the audit trail:** open the link, choose **Fork & Use** (free account), [connect your agent](https://mcpforx.com/connect), and ask it to run
*Health Actuarial Review Assistant*. No step pauses for review until you tick one. Here is
[what a shared record looks like](https://mcpforx.com/r/dGB9gOy6QD2R36q89bNaMezOCOdyIbpRAmi3WwpPk2E) (from a different, non-actuarial sample workflow).

**What the record does not show:** that the review was thorough or correct, or what your agent actually read. The workflow asks the agent to report only
routing values, the artifact's name and counts of findings, and to keep the findings with you. Whatever it does send is saved in your account, so the
confidentiality note above still applies.

**How the two compare in testing:** in a few small early runs they found about the same problems. The structured form was slower in most of them.
See the [evaluation](evaluation/README.md), which also sets out how the author's ownership of the platform is meant to be kept from biasing results.
The two versions are kept in step by hand, so one may run ahead of the other.

## Licence
MIT, see [LICENSE](LICENSE). The standards themselves belong to their publishers (see [NOTICE.md](NOTICE.md)).
