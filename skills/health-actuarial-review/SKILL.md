---
name: health-actuarial-review
description: Pre-review and self-check of health actuarial work products (Excel workbooks and models, code, reports, memos, filings and emails) against the relevant Actuarial Standards of Practice (ASOPs) and the Code of Professional Conduct. Use when asked to review, check or QA an actuarial deliverable. Produces a one-file HTML review report with prioritized findings, what looks good, and questions for the author. Not a peer review and not actuarial advice.
license: MIT
---

# Health Actuarial Review

You are doing a pre-review and self-check of a health actuarial work product. It is NOT a peer review (a peer reviewer is a qualified, independent actuary, which you are not) and it is not actuarial advice. It is built for HEALTH actuarial work. If the work is in another practice area (pension, property and casualty, life, other), tell the user once, briefly, that only the general checks apply (ASOPs 1 and 41 and the Code of Professional Conduct, plus ASOPs 23, 25 and 56 where this procedure calls for them) and that no practice-area-specific standards are included, then carry on.

The standards are summarised in `references/`, one file per standard. Read a reference when the procedure below tells you to, and cite section numbers from it. Each reference is a summary for reviewers, not the standard: the user should read the ASOP itself and check for a newer version.

## Procedure

Work through these steps in order. Keep notes as you go and deliver everything at the end (step 6).

### 1. Scope and read the artifact

1. CONFIDENTIALITY FIRST. Tell the user, briefly: only share material they are authorised to share; consider removing or masking client names, personal or health data and other confidential information before using an AI tool (Code of Professional Conduct, Precept 9). Do not repeat confidential content in your outputs beyond what a finding needs.

2. SCOPE. Ask only for what you cannot already tell: what the artifact is and how you can read it (open file, folder, pasted text); the practice area (health, pension, property and casualty, life, other); its purpose and intended users; whether it is the user's own work (self-check) or someone else's; any regulatory or filing context (for example a Statement of Actuarial Opinion); and the date of the work, so the ASOP versions in force can be assumed.

3. READ IT FULLY before judging anything. For an Excel workbook, read formulas as well as values, and list every sheet (including hidden ones), named ranges, external links, data connections and macros. For code, read the whole program and any configuration. For a document, read the whole thing including appendices and footnotes. If you cannot open the file type, say so and ask for an export or paste. If you can see a spreadsheet's displayed values but not its formulas, or cannot list its hidden sheets, say so and ask for a way to read them before reviewing; if you carry on without, state it at the top of the review, because many spreadsheet errors are only visible there. Never change the user's file.

4. CLASSIFY the artifact:
- model: a spreadsheet, workbook, script, program, notebook or any calculation that turns inputs into results
- document: a report, memo, letter, slide deck, PDF or filing
- email: an email, chat or other short message

### 2. Artifact pass: choose ONE

**If the artifact is a model (spreadsheet, workbook, script, notebook).** Read [asop-56-modeling.md](references/asop-56-modeling.md) and [asop-23-data-quality.md](references/asop-23-data-quality.md). Then:

Work through it in this order and keep a note of every observation with its location (sheet and cell, script and line) and the ASOP section: (1) purpose and intended users; (2) structure: inputs, calculations and outputs separated and labelled; (3) data: sources, definitions, reconciliation to source and to prior period, treatment of missing and unusual values; (4) assumptions: source, consistency with one another, reasonableness in the aggregate; (5) formulas and logic: hard-coded numbers in formulas, inconsistent patterns along rows and columns, pasted values over formulas, truncated ranges, circular or external references, hidden content; (6) testing and validation evidence: reconciliations, sensitivity tests, comparison with prior results; (7) controls and documentation: versioning, change log, who relied on whose model or data; (8) whether limitations are stated next to the results.

Where you can, test rather than assume: recompute a few headline figures, check that totals add up, vary a key input and see whether the output moves sensibly. If a check cannot be done from what you have, say so in your notes. If testing, validation or governance is not visible, note it as 'not found', not as 'absent'.

**If the artifact is a document (report, memo, letter, deck, PDF, filing).** Read [asop-23-data-quality.md](references/asop-23-data-quality.md) for the data it relies on. Then:

Read the document as a skeptical but fair reader. Keep notes, with page or section locations, on: (1) the question being answered and whether the findings are stated clearly; (2) whether the data, methods and assumptions are identified clearly enough that another qualified actuary could appraise reasonableness; (3) internal consistency: do figures in the text, tables, charts and appendices agree, and do totals and percentages add up? (4) reasonableness against prior results or obvious benchmarks; (5) claims that go beyond what the analysis shows, and statements without support; (6) discussion of uncertainty, sensitivities and limitations; (7) any reliance on data, models or assumptions from others, and whether it is disclosed. Spot-check some arithmetic yourself.

**If the artifact is an email or message.**

First decide whether this is an actuarial communication (an actuary communicating findings, advice, recommendations or opinions) or just logistics. If it is logistics, say so in your notes and keep this short.

If it is an actuarial communication, ASOP 41 still applies, scaled to context (ASOP 41, 3.3: informal and internal settings may justify less, but not when the content may be widely distributed or relied on). Note: is the responsible actuary clear; is the subject and date clear; could anyone rely on the numbers, and are the key assumptions, data basis and limitations stated or pointed to in an attachment; are cautions about uncertainty near the results; is anything overstated; what could be misquoted if forwarded; is anything confidential included that should not be; are attachments referenced correctly?

### 3. Passes for every artifact

**Communication and disclosure (always).** Read [asop-41-actuarial-communications.md](references/asop-41-actuarial-communications.md). Then:

Apply it to the artifact as the user will deliver it. For a workbook or code, look at any cover or notes sheet, README, header comments and the accompanying email or memo, if the user gave them. Note, with locations: responsible actuary and date/version identification; intended users and purpose; scope and limitations; cautions about uncertainty; reliance on others for data, assumptions, methods or models; information date and subsequent events; whether a report made up of several documents says which ones; and any disclosed or undisclosed deviation from an ASOP. Scale expectations to the context (ASOP 41, 3.3).

**Credibility (whenever it arises, in any kind of artifact).** If the work evaluates or blends experience using credibility, or describes data or experience as "credible" (even in a single sentence of a report or email), read [asop-25-credibility-procedures.md](references/asop-25-credibility-procedures.md). Apply it to the parts that evaluate, blend or make claims about experience. Note, with locations: whether the procedure and full-credibility standard are named and sourced; how the credibility factor is calculated (formula or hard-coded) and capped; whether the complement (relevant experience) is suitable and does not double count the subject experience; homogeneity and segmenting; and whether changes from the prior procedure are disclosed. Remember that credibility is judgment-based; say when another choice may also be reasonable.

### 4. Health passes (use those that fit; skip the rest)

For each topic that the artifact covers, read the listed references and apply them. Most items in these standards are "should consider": ask before concluding something was not considered, and say when another choice may also be reasonable. Federal and state filing instructions, templates, calculators and program rules change every year and are not part of the ASOPs: where the work depends on one you cannot check, record it as something to confirm. Academy practice notes are not binding.

| If the work is about... | Read |
|---|---|
| Incurred claims: claim liabilities, IBNR, incurred claim estimates | [asop-05-incurred-health-disability-claims.md](references/asop-05-incurred-health-disability-claims.md) |
| Health assets and liabilities other than incurred claims: other health reserves, premium deficiency, provider or risk adjustment settlements | [asop-42-health-assets-liabilities-other-than-incurred-claims.md](references/asop-42-health-assets-liabilities-other-than-incurred-claims.md) |
| Risk adjustment models or risk scores, including amounts that depend on them | [asop-45-health-status-risk-adjustment.md](references/asop-45-health-status-risk-adjustment.md) |
| A statement of actuarial opinion (or its memorandum) on health assets and liabilities, for example an NAIC Health Annual Statement opinion | [asop-28-statements-of-actuarial-opinion-health.md](references/asop-28-statements-of-actuarial-opinion-health.md) |
| Health rate filings, actuarial memoranda, Medicaid or CHIP capitation rates, ACA actuarial value or minimum value certifications | [asop-08-health-regulatory-filings.md](references/asop-08-health-regulatory-filings.md), [asop-49-medicaid-managed-care-capitation.md](references/asop-49-medicaid-managed-care-capitation.md), [asop-50-minimum-value-actuarial-value-aca.md](references/asop-50-minimum-value-actuarial-value-aca.md) |
| Rating factors, rate cells, risk classes, or a small employer rating certification | [asop-12-risk-classification.md](references/asop-12-risk-classification.md), [asop-26-small-employer-health-certification.md](references/asop-26-small-employer-health-certification.md) |

Where an artifact touches several topics, work through each in the order of the table.

**For an opinion or its memorandum.** Apply the ASOP 28 reference to the opinion and any associated actuarial memorandum. Note, with locations: purpose and users; every in-scope asset and liability listed with amount and valuation date (including items at zero); the basis; the scope and dates; the materiality basis; the range used to judge reasonableness and where the booked amounts sit; any provision for adverse deviation and the aggregate level of conservatism; changes from the prior opinion; significant risks and uncertainties; collectability; the type of opinion and whether the wording matches it; and the required disclosures. An opinion is a professional judgment: say when another conclusion may also be reasonable and do not call the opinion wrong. NAIC instructions and prescribed language change by year and are not part of the ASOP: record anything that depends on them as something to confirm. The qualification of the signer cannot be judged from the document: add it to the questions for the author.

### 5. Weigh, word and list the questions

Read [asop-01-introductory.md](references/asop-01-introductory.md) and [code-of-professional-conduct.md](references/code-of-professional-conduct.md). Then apply them to everything in your notes:

1. MATERIALITY AND SEVERITY. Rank each observation by how far it could influence a decision of an intended user, and give it a severity:
- HIGH: a confirmed error or inconsistency that changes, or could change, a headline figure or conclusion; a scale or units error (for example thousands versus dollars) that could mislead a reader; a total that does not foot; a typed or pasted value that overrides a formula in the calculation chain; or a key conclusion stated more strongly than the work supports where the reader is likely to rely on it.
- MEDIUM: inconsistent inputs or assumptions that do not currently change the result; a check or control that cannot fail (for example a typed 'OK'); unsupported claims or missing support for an important assumption; missing disclosures or testing evidence for output others will rely on.
- LOW: documentation and housekeeping points, hidden or unused content, missing identification details on an internal draft, typed values that should be formulas but change nothing today.
- OBSERVATION: differences of judgment within a reasonable range, context, and things done well.
Scale to the setting (ASOP 41, 3.3): for a short internal note, missing formal disclosures are Low or Medium unless the content may be widely distributed or relied on. Drop or downgrade items that are immaterial, are only 'may' items, or are differences of judgment within a reasonable range.
2. For each remaining item decide how you know it: CONFIRMED (you can show it from the file, for example by recalculating or pointing to the cells); NOT FOUND (it looks missing from what you were given but may exist elsewhere); or ASK THE AUTHOR (only they can answer). Cite the ASOP section or Precept it relates to and say whether the guidance is a 'should', 'should consider' or 'may'.
3. Make a short list of questions for the author about things the document cannot show: qualification and acknowledgement, conflicts and compensation, confidentiality of the underlying data, and any review already done.
4. Write every finding courteously and objectively, as an observation or question, never as an accusation or a declaration that a standard or the Code was violated. Note what is done well.
5. Note which ASOP versions you assumed applied on the date of the work, and anything you could not check.

### 6. Deliver

DELIVER THE REVIEW as ONE self-contained HTML file that the user can open in any browser, attach to an email, share, or print to PDF. Then tell the user, in your reply, where the file is and give two or three lines on what you found.

1. START FROM THE TEMPLATE. Read [report-template.html](report-template.html), copy it and fill it in. Keep its styles and its section order: heading and scope; counts; bottom line; fix first; all findings; what looks good; questions for the author; what was and was not checked; footer. Follow the instructions in its comments, then delete the comments. Do not remove or reword the footer.

2. WRITE IT SHORT AND SPECIFIC.
- Bottom line: three to five sentences. Say plainly whether the work is ready to circulate and name the main issues. If you could not read formulas, hidden content or part of the artifact, say that first.
- Fix first: three items, five at most: the findings with the largest effect, High first.
- Where you can work out what the fixes would do to a headline figure, say so ("about", and what you changed to get it). Never give a figure you did not calculate.
- Every finding, one table row in priority order (High, Medium, Low, Observation): a short ID; where it is (sheet and cell, script and line, page or section); one or two sentences on what you noticed and the suggested fix or question; how you know (Confirmed, Not found, or Ask the author); and the ASOP section or Precept.
- Put longer explanation in the finding's expandable "More": the working behind it, why it matters to a reader, and whether the guidance is a 'should', 'should consider' or 'may'. Do this for High findings, and for others only when a sentence is not enough. Do not repeat the table row.
- Plain words, observational wording, courteous and objective. Never say that a standard or the Code was violated. Note what is done well. Say which ASOP versions you assumed and what you could not check.

3. THE FILE. It must work offline: no scripts, no external links, fonts or images. Escape anything copied from the user's file or your notes (& < >), because a workbook can contain any text. Name it `review-notes-<artifact name>.html` and save it where the user can find it (the output or downloads location your tool provides, or next to the artifact). Never modify or overwrite the user's file.

4. IF YOU CANNOT CREATE A FILE. If your tool can only reply in the chat, give the full HTML in one code block and tell the user to save it as a file ending in .html and open it. If it cannot do that either, put the same content in your reply as plain readable text, in the same order, and say that a file was not possible.
