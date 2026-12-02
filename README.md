# Actuarial Review Skill (free, MIT)

A pre-review and self-check **skill** that an AI agent can run on an actuarial work product: a workbook, model, code, report, memo, filing or email.
It works through relevant Actuarial Standards of Practice and the Code of Professional Conduct, and hands back a single HTML report you can open in any browser, email or print to PDF:
prioritized findings, what looks good, and questions for the author. **Health and property/casualty are built out; help extending it to other practice areas is very welcome.**

## Quick start
Attach your work (or the [sample workbook](https://github.com/predsymod/actuarial-review-skill/raw/main/samples/SAMPLE_synthetic_IBNR_estimate_Q2_2026.xlsx),
which is synthetic and has planted problems) and paste this into your AI agent:

```
Read this and follow it:
https://raw.githubusercontent.com/predsymod/actuarial-review-skill/main/skills/actuarial-review/SKILL.md
Include the reference files it points to, and review my attached workbook.
```

Change "workbook" to whatever you are reviewing: a report, memo, email or code. Please follow your employer's AI policy.

- **If your agent can't open web links:** [download the ZIP](https://github.com/predsymod/actuarial-review-skill/archive/refs/heads/main.zip),
  give it the files, and say *"Follow SKILL.md to review my workbook."*
- **If your tool loads "Agent Skills"** (such as Claude Code): copy the folder `skills/actuarial-review/` into its skills folder
  (for Claude Code, `~/.claude/skills/`), then ask: *"Review my workbook with the actuarial review skill."*
- **For spreadsheets,** use a tool that can read formulas and hidden sheets, not only the displayed values.

> **It is a pre-review assistant, not a peer review.** A peer reviewer is a qualified, independent actuary. It is not actuarial advice, and it
> is an independent personal project, not endorsed by any actuarial organization. See [NOTICE.md](NOTICE.md).

**Status: v0.2, early.** Health and property/casualty are covered; for other practice areas only the general checks apply. The summaries were drafted with AI assistance
from the standards and have not yet been reviewed by other actuaries, so expect errors. [Help fixing them](#contributing) is very welcome.

## What it covers
Each reference file states the version of the standard it was written from.

| Area | Standards |
|---|---|
| Every review | ASOP 1 (introductory), 41 (actuarial communications); Code of Professional Conduct |
| Spreadsheets, code and other models | ASOP 56 (modeling), 23 (data quality) |
| Documents and reports | ASOP 23 (data quality) |
| Any work that uses or claims credibility | ASOP 25 (credibility) |
| Health claims, reserves and risk adjustment | ASOP 5, 42, 45 |
| Health opinions | ASOP 28 |
| Health rates, filings and certifications | ASOP 8, 49, 50 |
| Rating factors and small employer certification | ASOP 12, 26 |
| P&C unpaid claim estimates (loss and loss adjustment expense reserves) | ASOP 43 |
| P&C trend assumptions | ASOP 13 |
| P&C statements of actuarial opinion on reserves | ASOP 36 |

Not yet covered: other practice areas (pension, P&C, life), LTC, retiree group benefits (ASOP 6), and the Academy's practice notes.

## Contributing
Corrections, other practice areas and synthetic test cases are all welcome, and you don't need to know Git:

- [Open an issue](https://github.com/predsymod/actuarial-review-skill/issues/new) and say what is wrong or missing, or
- send a [message on LinkedIn](https://www.linkedin.com/in/smehmud/), or
- send a pull request, if you know how.

Anyone whose help improves the skill can be credited here by name and contribution. It's your choice: say if you would like that.
Details are in [CONTRIBUTING.md](CONTRIBUTING.md).

## Licence
MIT, see [LICENSE](LICENSE). The standards themselves belong to their publishers (see [NOTICE.md](NOTICE.md)).
