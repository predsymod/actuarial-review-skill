# Lean vs original structured tree, through a connected account (2026-11-25)

Filing memo (8 planted flaws), Haiku subagents, signed-in runs via the MCP tools (find_expertise with the exact code, then next_step). 3 runs per version. One grader. Not independently reviewed. Same brief as the earlier static and link-based runs.

| | Original (6 submits on this path) | Lean (4 submits) |
|---|---|---|
| Planted flaws found | 8/8, 8/8, 8/8 | 8/8, 8/8, 8/8 |
| Missing responsible actuary rated | Medium x3 (key: High) | Medium x3 |
| Tokens | 92.7K, 98.6K, 90.4K (mean 93.9K) | 95.1K, 88.0K, 90.3K (mean 91.1K) |
| Agent wall time | 61.6 s, 73.0 s, 51.9 s (mean 62.2 s) | 56.8 s, 41.7 s, 51.8 s (mean 50.1 s) |
| Server-recorded run time (first to last step) | 38 s, 51 s, 29 s (mean 39 s) | 27 s, 29 s, 32 s (mean 29 s) |
| Tool calls | 9, 11, 9 | 8, 7, 7 |

For comparison, static skill, Haiku, same memo: 100K, 100K, 102K tokens; 57 s, 79 s, 63 s. Structured through the link, same memo: 104K to 109K tokens, 99 s to 122 s.

Reading
- No quality difference on this artifact: every run found all 8 flaws and severity ratings were alike.
- Lean was about 18 to 25 percent faster and used about 3 percent fewer tokens (the token difference is within run-to-run noise). It saved about 2 tool calls.
- Through the connected account both structured versions were cheaper and faster than the same content through the share link (no flat.md fetch, fewer calls), and lean was somewhat cheaper and faster than the static skill. Small sample, one model, one artifact.
- All six runs saved the audit fields (artifact name and severity counts) on the run record.
- The finding counts differ run to run (3 to 5 High, 7 to 11 Medium), so counts are a rough outcome signal only.

Problems seen
- find_expertise has no code parameter. An exact code lookup works only if the whole query is the code. Told to "use code X", three of six first attempts searched with sentences, matched the wrong workflows (MEPS Annual Update, Reserve Tree) and left runs open at step 1. Prompts must say query="CODE".
- Step 1 routing lists conditions only for model and email; a document takes the default edge, which agents found confusing. An explicit edge for "document" would make the route record say why.
