# Held-out run 1: Haiku, two artifacts, 3 runs per form (2026-11-25)

Model: Haiku (subagents). Same brief for both forms; output limited to a findings list. Artifacts written by a separate agent that had not seen the skill; keys kept separately. Grading was done by one grader (the same person who ran the harness), not independently reviewed. A human actuary has not checked the keys.

## Filing memo (8 planted flaws)
| Run | Flaws found | Notes |
|---|---|---|
| Static 1 | 8/8 | |
| Static 2 | 8/8 | |
| Static 3 | 8/8 | |
| Structured 1 | 8/8 | |
| Structured 2 | 7/8 + 1 partial | vendor/PBM reliance gap raised only as a possible double count |
| Structured 3 | 8/8 | |

Severity (key: High = rate-increase arithmetic, missing actuary identification, age band): the age-band and arithmetic items were High in every run. The missing responsible actuary was High in 2 of 3 structured runs and 0 of 3 static runs. Several Medium-keyed items (category sum, 2024/2025 label, trend claim) were rated High by most runs of both forms.

## Clean memo (no planted flaws)
Every run of both forms (6 of 6) raised the 7.0% point estimate vs 7.4% latest year-over-year as a Medium. The key lists this as a judgment the memo discloses, so it counts as a false alarm; a reviewer could reasonably disagree and the key needs a human check. Both forms also raised 2 to 3 further Medium items (split method not shown, and similar). One structured run rated a Q3 data-maturity concern High, which the memo's cut-off paragraph already addresses.

## Cost (Haiku)
| | Static | Structured |
|---|---|---|
| Filing memo: tokens | 100K, 100K, 102K | 104K, 106K, 109K |
| Filing memo: wall time | 57 to 79 s | 99 to 122 s |
| Clean memo: tokens | 74K to 75K | 80K, 80K, 97K |
| Clean memo: wall time | 40 to 49 s | 62 s, 62 s, 124 s |

## Reading
- No quality difference on these artifacts with Haiku. H1 (static agents skip the communication pass) was not supported: every static run found the missing actuary and the reliance gaps.
- Structured cost somewhat more tokens and about twice the wall time, as before.
- Small severity hint (missing actuary rated High more often under structure) is 2 of 3 vs 0 of 3 and is not evidence.
- Clean-memo false alarms were equal; one structured run had a High false alarm.
- Not yet run: Sonnet batch, lazy-prompt test, larger or messier artifacts, repeats beyond 3.

## Addendum: one signed-in run through a third-party agent (Muse), filing memo
Run through the author's connected mcpforx account (MCP route, so a tracked run with a run record), not the anonymous link. Memo text pasted with line breaks flattened. One run only, model unknown, so it is a demonstration of the audit trail and not part of the comparison.
- Found 8/8 planted flaws. Missing responsible actuary rated Medium (key: High), as in most other runs.
- Seven steps delivered in order: scope, document pass, communication pass, health pass 1, health pass 3, health pass 4, weigh. Routing values sent: artifact_kind=document, health_path=claims, next_health=filings, next_health=rating.
- A run id was returned and is the handle for the server-side record.
