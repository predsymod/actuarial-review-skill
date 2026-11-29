# ASOP 45 Health Status Based Risk Adjustment

*Review reference. A summary written for reviewers, not the standard itself; see NOTICE.md.*

ASOP NO. 45, THE USE OF HEALTH STATUS BASED RISK ADJUSTMENT METHODOLOGIES: WHAT TO CHECK WHEN REVIEWING A WORK PRODUCT

Source: Actuarial Standards Board, ASOP No. 45 (adopted January 2012, Doc. No. 164), effective for professional services using health status based risk adjustment methodologies performed on or after July 1, 2012 (1.4). This is a paraphrased review aid with section references. It is not the standard and not actuarial advice. Before relying on any point, read the ASOP at actuarialstandardsboard.org (Standards of Practice, No. 45) and check for a newer revision. Cite section numbers, not this summary. Used with ASOPs 1, 23, 41 and 56; ASOP 25 where credibility of condition categories matters.

1. DOES IT APPLY? (1.1, 1.2)
- It applies to actuaries who use commercial, publicly available or other health status based risk adjustment models or software to quantify differences in morbidity across organizations, populations, programs and time periods.
- It does NOT apply to actuaries designing such models. Those who design, review or change risk classification systems should be guided by ASOP 12 (Risk Classification).
- 'Health status based' means using claims, pharmacy claims, lab results, health risk appraisals or other data on underlying conditions or treatment, as well as demographics such as age and gender (2.8).
- Key terms: carve-out (2.1), coding (2.2), condition category (2.3), estimation period (2.6), morbidity (2.9), program (2.10), recalibration (2.11), risk adjustment (2.12), risk weight (2.13).

2. MODEL SELECTION AND IMPLEMENTATION (3.1)
The actuary should select an appropriate model and implementation based on professional judgment, considering:
- Intended use (3.1.1): how far the model was designed to estimate what the actuary is trying to measure. For example a model built for total allowed costs may not fit paid costs for a high-deductible plan, or a single service category such as pharmacy.
- Impact on the program (3.1.2): whether the system may change behaviour through incentives. For example a plan's own cost or a provider's prior charges may be inappropriate as a variable when risk adjustment drives payment.
- Model version (3.1.3): consider the specific version; if a new version of a model previously used, consider the materiality of the changes, and if no description of changes exists, consider comparing results under different versions.
- Population and program (3.1.4): whether they are reasonably consistent with those used to develop the model (commercial versus Medicare versus Medicaid; Medicaid programs that carve out pharmacy or mental health).
- Timing (3.1.5): differences between model development and application in incurral period, estimation period and claims run-out period.
- Transparency (3.1.6): the level appropriate to the use, and whether the model allows it (some do not allow risk weights to be published).
- Predictive ability (3.1.7): the model's predictive ability and the characteristics of the performance measures commonly used.
- Reliance on experts (3.1.8): consider whether those relied on are experts in risk adjustment and understand how far the model has been reviewed by such experts.
- Practical considerations (3.1.9): cost, familiarity and availability.

3. INPUT DATA (3.2)
- The type of input data should be reasonably consistent with the data used to develop the model, and across the organizations, populations and time periods being compared. If that is not possible, the actuary should document why the data and model were combined and any adjustments made to address data limitations. If there is not enough information on the quality and type of input data, consider whether use of the model is appropriate.
- Consider: provider contracts (fee-for-service versus capitation can cause differences driven by data quality rather than morbidity) (3.2.1); how the model treats diagnostic services and whether those data should be input (3.2.2); coding and other data issues: the accuracy and completeness of diagnosis or service coding across organizations and time (3.2.3). The standard does not require the actuary to quantify how much of a measured difference is coding versus true morbidity, but the actuary should consider how coding, incomplete data and other issues affect results and whether adjustments (phase-in, alternate models, adjustment for coding changes over time or across organizations) are appropriate.

4. OTHER PRACTICE POINTS (3.3 to 3.8)
- Program specifics (3.3): for example reinsurance may affect the impact of high-cost individuals, and carve-outs may remove services from the cost at risk.
- Individuals with limited data (3.4): consider minimum criteria for inclusion (for example months of eligibility in the incurral period) and, where not met, an appropriate morbidity measure, such as an age/gender factor, an average risk score, or excluding them while dampening results.
- Model and methodology limitations (3.5): consider limitations in the data, model and program fundamentals; results may be modified before application. If applying a model to a population it was not designed for, consider adjustments such as recalibration and regrouping of condition or demographic categories.
- Recalibration (3.6): consider its necessity and advantages given resources, materiality, appropriateness of the unadjusted weights, transparency and data limits; consider the credibility of data for specific condition categories before changing the model, and the reasonability and implications of any changes to relative weights.
- Combination with other rating variables (3.7): consider whether variables such as age, gender, industry or area already capture morbidity that the risk adjustment model captures, and modify accordingly.
- Budget or cost neutrality (3.8): where the aim is to shift funds without changing the overall budget, consider changes in group composition between historic and projected periods, changes in data coding and quality, program changes and anything else that could materially affect overall results.

5. DISCLOSURES (4)
Refer to ASOP 41 (4.1). Include as applicable: the ASOP 41 section 4.2 disclosure (a material assumption or method prescribed by law), section 4.3 (reliance on others for a material assumption or method) and section 4.4 (other material deviations from this ASOP) (4.2). The standard has no further specific disclosure list, so ASOP 41's disclosures (intended users, purpose, limitations, reliance, information date) carry most of the weight.

PRACTICAL PROMPTS FOR HCC-STYLE RISK SCORE WORK (reviewer's suggestions, NOT requirements of the ASOP; they illustrate sections 3.1 to 3.8)
- Which model and which version or year is used (for example a government-published HCC model), and does it match the population and the benefit year being measured? If the version changed, is the effect shown (3.1.3)?
- Are the population and program the one the model was built for (commercial, Medicare, Medicaid, individual market) (3.1.4)? Are age/sex and condition categories mapped correctly, including code set updates?
- Eligibility and exposure: how are partial-year members handled and what is the minimum eligibility rule (3.4)?
- Data completeness: is claims run-out sufficient for the estimation period, or are scores for recent periods understated (3.1.5, 3.2.3)? Are diagnosis capture rates compared across organizations or years? Are carved-out services excluded consistently?
- Normalization: are risk scores normalized or calibrated consistently with the comparison being made, and is any budget-neutrality adjustment described (3.8)?
- Is the effect of risk scores on a payment or rate shown with sensitivity, and are condition categories with thin data treated cautiously (3.6)?
- Are model documentation, software version and input file versions recorded so the run can be repeated?

HOW TO REPORT FINDINGS FROM THIS SKILL
- For each point give: where it is (sheet and cell, script and line, page, section), the ASOP 45 section, what is missing or unclear, why it matters, and a suggested fix or question for the author.
- Nearly every item here is a 'should consider': if the actuary considered it and reasonably set it aside, that is not a deviation (ASOP 1, 2.1). Ask before concluding it was not considered.
- Separate 'not found in the material I was given' from 'cannot tell without asking the author'. Use observational wording and do not declare a standard violated.
- This is a reviewer's aid. It does not replace professional judgment, and it is not an actuarial communication or advice.
