# ASOP 25 Credibility Procedures

*Review reference. A summary written for reviewers, not the standard itself; see NOTICE.md.*

ASOP NO. 25, CREDIBILITY PROCEDURES: WHAT TO CHECK WHEN REVIEWING A WORK PRODUCT

Source: Actuarial Standards Board, ASOP No. 25 (adopted December 2013, Doc. No. 174), effective for professional services with respect to credibility procedures performed on or after May 1, 2014. This is a paraphrased review aid with section references. It is not the standard and not actuarial advice. Before relying on any point, read the ASOP at actuarialstandardsboard.org (Standards of Practice, No. 25) and check for a newer revision. Cite section numbers, not this summary.

NOTE ON A STALE CROSS-REFERENCE: the 2013 text says that if its guidance conflicts with ASOP No. 35 (pension noneconomic assumptions), ASOP 35 governs (1.2). The ASB's current list shows ASOP 35 repealed effective January 1, 2025, with ASOP 27 now covering the selection of assumptions for measuring pension obligations. For pension work, check ASOP 27 and whether the ASB has updated this cross-reference.

1. DOES IT APPLY? (1.2, 3.1)
It applies to actuarial services involving credibility procedures when: (a) the actuary is required by law to evaluate credibility; (b) the actuary chooses to evaluate the credibility of the subject experience, or states in a communication that credibility has been evaluated in accordance with this ASOP; (c) the actuary is blending subject experience with other experience; or (d) the actuary represents the data being used as statistically or mathematically credible.
So a statement such as 'the experience is fully credible' or a blend of company experience with industry or manual data brings it into scope. Typical uses include pricing, ratemaking, prospective experience rating and reserving (3.1). Credibility procedures serve two purposes: evaluating subject experience for use in setting assumptions without reference to other data, and improving the estimate of the parameter under study (3.1).

2. KEY TERMS (2)
Credibility is a measure of the predictive value, in the statistical sense, that the actuary attaches to a set of data (2.1). A credibility procedure is either the evaluation of subject experience on its own, or identifying relevant experience and selecting and applying a method to blend it with the subject experience (2.2). Full credibility is the level at which the subject experience is given full predictive value, often based on a chosen confidence interval (2.3). Relevant experience is data, including data other than the subject experience, that in the actuary's judgment predicts the parameter under study (2.4). Subject experience is the specific data drawn from the experience under consideration for predicting the parameter (2.7). Risk characteristics and a risk classification system are defined in 2.5 and 2.6.

3. CHOOSING THE PROCEDURE (3.2, 3.4)
- Use an appropriate procedure when deciding whether subject experience has full credibility or when blending it with relevant experience. It may differ by practice area and application; extra review may be needed to satisfy law (3.2).
- Consider whether the procedure is expected to give reasonable results, is appropriate for the intended use and purpose, and is practical to implement given cost and benefit (3.2 a to c).
- Apply procedures that appropriately consider the characteristics of both the subject experience and the relevant experience, and consider the predictive value of recent experience compared with earlier periods (3.2).
- Professional judgment is expected. Credibility is not always a precise mathematical process: assigning full, partial or zero credibility without a rigorous model can be acceptable (3.4).

4. RELEVANT EXPERIENCE (3.3)
- Use care and judgment. The relevant experience should have characteristics similar to the subject experience, for example demographics, coverages, frequency, severity or other determinable risk characteristics. If it does not meet those criteria and cannot be adjusted to, it should not be used.
- Consider how far the subject experience is itself part of the relevant experience. If it is a material part, use professional judgment on whether and how to use that relevant experience.
- If no relevant experience is available, use professional judgment in setting the estimate, considering the available subject experience.

5. HOMOGENEITY (3.5)
- Consider the homogeneity of both the subject and relevant experience. Segments may not represent the whole, and treating them separately can improve predictive value. Weigh the homogeneity of the data against the size of the data set.

6. DISCLOSURES (4.1)
- Whenever appropriate in the actuary's professional judgment, disclose the credibility procedures used and any material changes from prior procedures.
- As applicable, include the ASOP 41 disclosures: section 4.2 (a material assumption or method prescribed by law), section 4.3 (reliance on others for a material assumption or method), and section 4.4 (any other material deviation from this ASOP).

BACKGROUND THAT IS NOT PART OF THE STANDARD (Appendix 1, informational only)
The appendix describes classical (limited fluctuation) credibility, where partial credibility is based on the square root of the ratio of actual claims to the full credibility standard; empirical procedures; Bayesian credibility including greatest accuracy (Buhlmann) credibility of the form n/(n+k); credibility built into generalized linear and mixed-effects models; and common bases such as claims, losses, premiums and exposures. These are examples, not requirements.

PRACTICAL PROMPTS FOR REVIEWING SPREADSHEETS, CODE AND REPORTS (reviewer's suggestions, NOT requirements of the ASOP)
- Is the credibility procedure named, and is the full credibility standard stated with its source (confidence level, tolerance, claim count or exposure basis)?
- Is the credibility factor calculated from the data or hard-coded? Is it capped at 100%, and is the volume measure the one the standard is based on?
- What is the complement of credibility (the relevant experience, manual rate or prior assumption) and why is it suitable and similar to the subject experience? Is the subject experience double counted inside it?
- Is a change from last period's procedure or factor shown and explained?
- Are small segments, large claims or unusual years treated consistently?
- Do statements like 'credible', 'fully credible' or 'statistically significant' appear without support? That would trigger the ASOP.

HOW TO REPORT FINDINGS FROM THIS SKILL
- For each point give: where it is (sheet and cell, page, section), the ASOP 25 section, what is missing or unclear, why it matters, and a suggested fix or question for the author.
- Separate 'not found in the material I was given' from 'cannot tell without asking the author'.
- Credibility is judgment-based: say 'a different choice may also be reasonable' unless the approach plainly falls outside a reasonable range.
- Use observational wording ('I could not find...', 'does not appear to...'). Do not declare that a standard was violated.
- This is a reviewer's aid. It does not replace professional judgment, and it is not an actuarial communication or advice.
