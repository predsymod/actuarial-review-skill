# Evaluation plan: static skill vs structured workflow

**Status: early, small runs only (see [results/](results/)).** So far no quality difference between the two forms on the artifacts tried; the
samples are too small, and the grading too informal, to conclude much. The plan below was written before the comparison runs so the measures could
not be chosen after seeing the answer; those early runs do not yet follow all of it.

## The question
The same review content exists in two delivery forms:

| | Static (this repository) | Structured (a decision tree on mcpforx) |
|---|---|---|
| Delivery | The agent reads `SKILL.md` and opens the reference files it chooses | The agent is given one step at a time; the server enforces order and routes using a few agreed routing values |
| Content | `references/*.md` and `SKILL.md` | The same text, split into the same steps |
| Where findings live | In the agent's session | In the agent's session (the server receives routing values only) |

The content is the same text on purpose, so differences come from **delivery**, not from better or worse wording. (A few phrases were reworded here after the structured
version was published; the evaluation freezes both versions before any run.)

**Conflict of interest:** the author owns the platform that hosts the structured version. That is why the measures, test set and grading rules are
fixed here first, why some artifacts are held out, and why all results will be published, including any where the static form wins or the forms tie.

## Size facts (measured, not hypotheses)
- Static: `SKILL.md` about 15K characters plus 15 reference files, 140K characters in total (about 35K tokens if an agent opened them all).
- For a typical workbook review the relevant material is `SKILL.md` plus about 9 references: roughly **95K characters (about 24K tokens)**.
- The structured path for the same review delivers essentially the same text across 7 steps: also about 95K characters.
- So structure does **not** by itself save tokens against an agent that reads only the references it needs. It saves against an agent that opens everything.

## Hypotheses: where structure might win
Each is something that could be false.

| # | Hypothesis | How it would show up |
|---|---|---|
| H1 | **Completeness of passes.** Static agents skip or merge passes (communication and disclosure is the easy one to skip); structured agents cannot | Recall on planted communication/disclosure flaws (cover page, qualification, dates) |
| H2 | **Right standards for the artifact.** Routing gives the right references; static agents over- or under-select | Precision and recall of standards cited (cites ASOP 5 for IBNR; does not cite ASOP 49 for a non-Medicaid memo) |
| H3 | **Consistency.** Less run-to-run variation in what is found and how it is rated | Overlap of findings between repeated runs; spread of severity ratings |
| H4 | **Weaker or cheaper models follow it better.** Short steps are easier than a 15K-character procedure plus references | Same measures on smaller models |
| H5 | **Severity discipline.** The weigh step is reached with notes in hand and the rubric fresh | Severity agreement with the answer key |
| H6 | **Fewer false alarms** from not applying standards that do not fit | False positives on artifacts with no planted flaws |

## Where static might win (also hypotheses)
- **Simplicity and portability.** No server, works offline, works in any agent that can read files, no loop of requests to complete.
- **Cross-cutting findings.** Having everything in context at once can help a capable model connect issues across passes (for example a units label and a cover claim).
- **Latency.** The structured form needs about 6 round trips; the static form does not.
- **Fewer failure modes.** Agents that cannot repeat web requests, or lose the state token, cannot run the structured form at all.
- **Tie.** For strong agents the two may simply be equivalent, in which case structure's case rests on non-quality properties (below).

## Properties that are not about review quality
Reported separately and never mixed into the quality comparison: the structured form lets the server see only routing values (privacy by design), supports anonymous usage
counts and step funnels, can be composed from other workflows, and is easier to extend with enforced gates. The static form is simpler to audit and to fork.

## Test set
- **Tuning set (visible while developing):** the synthetic IBNR workbook (10 planted flaws, answer key kept out of this repo).
- **Held-out set (never used for tuning):** at least 6 artifacts written by someone other than the person who edited the skill, covering a workbook, a rate filing memo, an
  opinion memo, a risk adjustment workbook, an email, and at least **two clean artifacts with no planted flaws** (to measure false alarms). Each with a separate answer key.
- Contributions of artifacts and keys are welcome (see CONTRIBUTING.md). Keys are never placed where an agent running the skill can read them.

## Measures (fixed in advance)
1. **Recall:** planted flaws found (matched by location and substance), by category.
2. **Precision:** findings that are real, planted or genuine; unsupported or wrong findings counted as false positives.
3. **False alarms on clean artifacts.**
4. **Severity calibration:** agreement with the answer key's severity.
5. **Wording discipline:** claims that a standard or the Code was "violated"; practice notes or guidelines called requirements. Target zero.
6. **Standards cited:** correct, missing and irrelevant.
7. **Consistency:** overlap of findings across repeated runs of the same artifact.
8. **Cost:** tokens, tool calls, wall time.
9. **Failure rate:** runs that did not complete or skipped required passes.

## Procedure
- Freeze both versions (a commit hash for the static skill, an export of the tree) and record agent and model versions.
- Each artifact is run 3 times per form per model. Fresh sessions, no memory, the same user prompt.
- Findings are graded by a grader who has the key, with a human actuary spot-checking a sample. Where a human disagrees with the grader, the human wins and the disagreement is reported.
- Report every run, not a selection; report variance; show cases where the forms differ.

## Limits we already know about
Planted flaws on synthetic artifacts measure how well each form finds known problems, not how good a peer review is. LLM graders can share biases with the models being
graded. Sample sizes will be small at first. The agents available to the author may not cover other model families: collaborators who run other agents are very welcome.

## First step
A small pilot (one artifact, a few runs per form) to check that the harness and grading work, clearly labelled as a pilot. Results will be added here as `results/`.
