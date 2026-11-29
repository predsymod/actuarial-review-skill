# ASOP 23 Data Quality

*Review reference. A summary written for reviewers, not the standard itself; see NOTICE.md.*

ASOP NO. 23, DATA QUALITY: WHAT TO CHECK WHEN REVIEWING A WORK PRODUCT

Source: Actuarial Standards Board, ASOP No. 23 (revised edition, adopted December 2016, Doc. No. 185). It applies to work products for which data were provided to or developed by the actuary on or after April 30, 2017 (1.4). This is a paraphrased review aid with section references. It is not the standard and not actuarial advice. Before relying on any point, read the ASOP at actuarialstandardsboard.org (Standards of Practice, No. 23) and check for a newer revision. Cite section numbers, not this summary. ASOP 23 applies to every actuarial assignment that uses data (together with ASOPs 1 and 41).

1. SCOPE AND KEY TERMS (1.2, 2)
- Covers selecting data, reviewing data, using data and relying on data supplied by others. It also covers an actuary who prepares data that other actuaries will use: apply the relevant parts as if using it. It does not apply to a wholly hypothetical data set, and it does not require an audit of the data (1.2).
- Data means numerical, census or classification information, or information derived from it. It does not include general or qualitative information. Assumptions are not data, though data are used to develop them (2.3).
- Appropriate data are suitable for the intended purpose and relevant to the system being analysed (2.1). A review is an examination of the obvious characteristics of the data to see whether they look reasonable and consistent for the assignment, and is less detailed than an audit (2.5). Sufficient means enough data elements or records for the analysis (2.6).

2. SELECTING DATA (3.1, 3.2)
- Appropriate data that are accurate and complete may not exist. The actuary should use the data that, in professional judgment, allow the analysis, and disclose known significant limitations and their implications (3.1).
- In choosing data the actuary should consider the data elements wanted and alternatives, and weigh: (1) whether the data are appropriate, including sufficiently current; (2) reasonableness, especially internal consistency; (3) reasonableness against relevant external information that is readily available and known to the actuary; (4) sufficiency; (5) known significant limitations; (6) availability of other data against how practical it is to collect; (7) sampling methods, if used (3.2).

3. REVIEWING DATA (3.3)
- The actuary should perform a review unless, in professional judgment, it is not necessary or not practical, taking into account the purpose, constraints, and the checking or audit already done by others. A review may not reveal defects.
- If no review was done, the work should say so, why, and any resulting limits on use (4.1 c).
- If a review was done the actuary should: make a reasonable effort to determine the definition of each data element used; make a reasonable effort to identify questionable values and significantly inconsistent relationships; consider further steps to improve quality when such problems could significantly affect the analysis and it is practical; disclose in summary form unresolved questionable values that could significantly affect the analysis (4.1 d) and any significant steps taken to improve the data (4.1 e).
- Where similar work was done for the same or recent periods and consistency can reasonably be expected, consider comparing current data with the prior data; if the prior data are not held, consider requesting them.

4. USING DATA (3.4)
The actuary makes a professional judgment among these situations:
(a) the data are of acceptable quality;
(b) the data need enhancement and it is practical to obtain additional or corrected data;
(c) judgmental adjustments or assumptions can be applied to the data. These should be disclosed (4.1 f). If the data, even adjusted, may leave results highly uncertain or significantly biased, the actuary may complete the work but should disclose the possible uncertainty or bias and, if reasonably determinable, its nature and potential size (4.1 g). Alternatively the actuary may compensate by adjusting the results (for example widening the range of reasonable estimates) and disclose that (4.1 f);
(d) the data are likely to contain significant defects: find out, if practical, what checking, verification or audit has been done, and if a more extensive review is judged needed, arrange it before completing the work;
(e) the data are so inadequate they cannot serve the purpose: obtain different data, complete (with the principal's consent) only the parts for which the data are suitable, or decline. If a regulator or other governmental authority requires data the actuary considers unsuitable, the actuary may use them subject to the section 4 disclosures.

5. RELIANCE ON OTHERS (3.5, 3.6, 3.8)
- Accuracy and completeness of data supplied by others are the responsibility of the suppliers. The actuary may rely on them subject to the review and use guidance (3.3, 3.4) and should disclose the reliance (3.5, 4.1 h).
- The same applies to other information relevant to using the data, such as contract provisions, plan documents and reinsurance treaties: the supplier is responsible for its validity and completeness; the actuary may rely unless it is or becomes apparent it is unsuitable. If it looks unsuitable, or conflicts with the data, use professional judgment on whether to use it, and consider disclosing when relevant information provided is not used (3.6).
- The actuary is not required to determine whether supplied data are falsified or intentionally misleading, to compile extra data just to hunt for questionable values, or to audit the data (3.8).
- Data may be confidential and should be handled consistently with Precept 9 of the Code of Professional Conduct (3.7).

6. DISCLOSURES (4.1)
Any communication of work subject to this standard should comply with ASOP 41. It may satisfy some or all of the items below by referring to other communications available to the intended users. When relevant and material it should contain: (a) the source(s) of the data; (b) limits on use due to uncertainty about data quality or relevant information; (c) whether a data review was performed, and if not why and the resulting limits; (d) in summary form, unresolved concerns about questionable values that could significantly affect the work; (e) in summary form, significant steps taken to improve the data; (f) in summary form, significant judgmental adjustments or assumptions applied to the data or results; (g) highly uncertain or potentially significantly biased results, with nature and potential size if reasonably determinable; (h) the extent of reliance on data and related information from others; (i) ASOP 41 section 4.2 disclosure if a material assumption or method was prescribed by law; (j) ASOP 41 section 4.3 disclosure if the actuary disclaims responsibility for a material assumption or method set by another party; (k) ASOP 41 section 4.4 disclosure for any other material deviation from this ASOP.

PRACTICAL PROMPTS FOR REVIEWING SPREADSHEETS, CODE AND REPORTS (reviewer's suggestions, NOT requirements of the ASOP)
- Is the source of each dataset named (system, extract date, who supplied it)? Is there a data dictionary or a statement of how each field is defined?
- Do record counts and key totals reconcile to the source or to last period's figures? Are year-over-year or period-over-period movements explained?
- How are missing values, duplicates, outliers, and out-of-range or impossible values handled? Are hard-coded overrides or manual edits flagged and disclosed?
- Is the data current enough for the purpose, and is the data cut-off date stated?
- Where data came from someone else, does the document say what the actuary did and did not check?

HOW TO REPORT FINDINGS FROM THIS SKILL
- For each point give: where it is (sheet and cell, query or script and line, page, section), the ASOP 23 section, what is missing or unclear, why it matters, and a suggested fix or question for the author.
- Separate 'not found in the material I was given' from 'cannot tell without asking the author'. The actuary may have reviewed the data without writing it down; ask before assuming no review happened.
- Use observational wording ('I could not find...', 'does not appear to...'). Do not declare that a standard was violated.
- The standard allows professional judgment, for example not reviewing data where that is not necessary or practical. Flag a missing review only where the work does not say so, or the stakes make it hard to justify.
- This is a reviewer's aid. It does not replace professional judgment, and it is not an actuarial communication or advice.
