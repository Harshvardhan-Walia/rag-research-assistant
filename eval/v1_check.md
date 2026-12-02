# v1 check against my charting notes

## Q1: What problems come from the overlap between the AI Act and the MDR?
Expected: AI Act + MDR overlap (risk mgmt, tech docs, QMS, PMS), inconsistent terms, AI Act high-risk doesn't upgrade MDR class (AI Act paper p.3-5)

v1 answer:"answer": "Risk -> Mitigation pairs based on the context:\n\n1. **Inconsistencies in terminology and definitions (User, Provider, Risk)**\n   - **Risk:** Inconsistent definitions of terms like User, Provider, and Risk in the AIA and MDR.\n   - 
**Mitigation:** Further in-depth analysis at a clause level is needed to identify the level of harmonization in both documents.\n\n2. **Potential duplication or inconsistencies in standards**\n   - 
**Risk:** Different sets of harmonized standards will be designed to comply with the AIA and another set for the MDR, which might contain duplications or inconsistencies.\n   - 
**Mitigation:** None explicitly mentioned, but the context suggests the need for further analysis to identify conflicting scenarios.\n\n3. 
**Overlapping requirements leading to compliance challenges**\n   - 
**Risk:** Overlapping requirements in the AIA and MDR, such as Risk Management System, TD, Quality Management System, and Post-Market Surveillance, might challenge relevant MD stakeholders.\n   - 
**Mitigation:** Interoperability will occur between the AIA and the MDR, but potential duplication or inconsistency should be considered.\n\n4. 
**Conflicting use of terminologies**\n   - 
**Risk:** Different disciplines in the MD industry, such as AI and Computer Science, may use different terminologies, leading to conflicts.\n   - **Mitigation:** Guidelines are needed for adequate Technical Documentation (TD) of AI-based SaMD, including guidance for documenting predefined changes in post-market settings.\n\n5. 
**Potential for duplicated or conflicting clauses in compliance**\n   - **Risk:** The requirements in the AIA and MDR could show duplicated or conflicting clauses for the compliance of AI-based SaMD.\n   - 
**Mitigation:** Further research work should consider potential inconsistencies among the MDR, the AIA, and the MDR/IVDR.\n\n6. 
**Record-keeping requirements**\n   - 
**Risk:** The Record-Keeping requirement in the MDR might be seen as 'new' and could conflict with Post-Market Surveillance requirements.\n   -
**Mitigation:** Further analysis should be conducted on a clause level in the AIA and MDR to identify conflicting scenarios. Some ISO/IEC standards may support the implementation of Record-Keeping.\n\n7. 
**DLC of AI systems not part of standardization work plans**\n   - 
**Risk:** The DLC of AI-based SaMD is not part of the preliminary standardization work plan to support the AIA.\n   - 
**Mitigation:** These standards should be analyzed to inspect the level of support for the DLC of AI-based SaMD. Guidelines are needed for adequate TD of AI-based SaMD.",
  "sources": [
    "papers/A_Review_of_the_Artificial_Intelligence_Act_Proposal_and_the_Medical_Device_Regulation.pdf",
    "papers/A_Review_of_the_Artificial_Intelligence_Act_Proposal_and_the_Medical_Device_Regulation.pdf",
    "papers/A_Review_of_the_Artificial_Intelligence_Act_Proposal_and_the_Medical_Device_Regulation.pdf",
    "papers/A_Review_of_the_Artificial_Intelligence_Act_Proposal_and_the_Medical_Device_Regulation.pdf",
    "papers/A_Review_of_the_Artificial_Intelligence_Act_Proposal_and_the_Medical_Device_Regulation.pdf",
    "papers/Beyond_the_Black_Box_Harmonizing_AI-Driven_Medicine_with_Ethical-Legal_Imperatives_to_Safeguard_Human_Autonomy_and_Accountability.pdf"
    
Verdict: partly — got the overlap (all 4: RM, TD, QMS, PMS) and the terminology conflict; missed the class mismatch (Class I MDR + high-risk AI Act). Retrieval: 5/6 chunks from the right paper.
Error: says Record-Keeping is new "in the MDR", but the paper says it's an AI Act requirement (Art. 12) not in the MDR; says "conflict" with PMS where the paper says "associated".

## Q2: How can continuously learning AI devices be updated without a new conformity assessment?
Expected: predetermined changes in tech docs (Recital 66, like FDA PCCP) (AI Act paper p.4-5)
v1 answer:"answer": 
"Risk -> Mitigation pairs based on the provided context:\n\n

Risk: Unlocked AI systems may need a new conformity assessment when they are continuously retrained and their intended use or device class may be affected.\n

Mitigation: Pre-documented changes do not require a new conformity assessment if they are not considered substantial modifications.\n\n

Risk: The documentation of pre-defined changes in unlocked AI systems may be inadequate.\n

Mitigation: Guidelines such as the Predetermined Change Control Plan (PCCP) for AI/ML-enabled Device Software Functions by the US FDA should be followed to ensure appropriate documentation.\n\n

Risk: Post-Marketing Surveillance may be insufficient to address risks from unlocked AI systems.\n

Mitigation: Post-Marketing Surveillance is outlined as key for addressing risks from unlocked AI systems.\n\n

Risk: Continuous learning AI systems may introduce bias from feedback loops, affecting robustness.\n

Mitigation: AI systems must be developed to mitigate bias from feedback loops to ensure robustness.\n\n

Risk: The requirements of the AIA may have gaps in documentation of pre-defined changes.\n

Mitigation: The AIA acknowledges that TD does not require a specific standard but outlines clear requirements in Annex IV, and standards like ISO/IEC 5338 can support these requirements.",
  "sources": [ "papers/A_Review_of_the_Artificial_Intelligence_Act_Proposal_and_the_Medical_Device_Regulation.pdf",
    "papers/A_Review_of_the_Artificial_Intelligence_Act_Proposal_and_the_Medical_Device_Regulation.pdf",
    "papers/A_Review_of_the_Artificial_Intelligence_Act_Proposal_and_the_Medical_Device_Regulation.pdf",
    "papers/A_Review_of_the_Artificial_Intelligence_Act_Proposal_and_the_Medical_Device_Regulation.pdf",
    "papers/A_Review_of_the_Artificial_Intelligence_Act_Proposal_and_the_Medical_Device_Regulation.pdf",
    "papers/A_Review_of_the_Artificial_Intelligence_Act_Proposal_and_the_Medical_Device_Regulation.pdf"
    
Verdict: found — got pre-documented changes with no new conformity assessment (Recital 66 idea, not named) and the FDA PCCP comparison. Issues: pair 3's mitigation just restates the risk; a "how" question was forced into Risk → Mitigation format by the prompt. Retrieval: 6/6 chunks from the right paper.


## Q3: Why do existing liability rules struggle with harm caused by AI medical devices?

Expected: legal "defect" can't capture drift/bias; near-impossible proof burden for patients (Black Box p.2-3)

v1 answer:"Risk -> Mitigation\n\n
Risk: Traditional liability rules struggle to address the complexities introduced by autonomous, adaptive, and often opaque AI systems in medicine.\n

Mitigation: Propose a functional liability framework based on Levels of Autonomy (LoA) that integrates with the EU's multi-layered regulatory ecosystem to distribute responsibility among all actors in the healthcare chain.\n\n

Risk: Manufacturer liability for defects is insufficient for adaptive AI and distributed responsibilities.\n

Mitigation: Suggest assimilating intelligent medical devices into existing product liability regimes, such as the Product Liability Directive (PLD), which includes software as a product and facilitates claims by alleviating the burden of proof in complex cases.\n\n

Risk: Specific regulations like the EU's Medical Device Regulation (MDR) and In Vitro Diagnostic Regulation (IVDR) already provide a detailed, risk-based framework, making an alternative classification challenging.\n

Mitigation: Advocate for a functional method that considers the specific characteristics of the technology, its level of autonomy, its intended use, and the complex web of actors involved (developers, manufacturers, healthcare institutions, clinicians, patients).\n\n

Risk: The existing legal paradigm, grounded in human action and fault-based liability, struggles to accommodate the complexities introduced by AI.\n

Mitigation: Develop harmonized rules that address consent, professional liability, healthcare innovation, risk-sharing, and no-fault compensation in the context of AI in medicine.\n\n

Risk: Cybersecurity vulnerabilities in medical devices can lead to liability.\n

Mitigation: Mandate cybersecurity risk management and incident reporting for healthcare providers and device manufacturers under the Network and Information Systems Directive (NIS 2 Directive) to protect against external threats.\n\n

Risk: Data governance, transparency, human oversight, robustness, and cybersecurity are high-risk areas for medical AI.\n

Mitigation: Classify high-risk medical AI systems and require robust data governance, transparency, human oversight, and cybersecurity measures to mitigate potential harm.",
  "sources": [
    "papers/Beyond_the_Black_Box_Harmonizing_AI-Driven_Medicine_with_Ethical-Legal_Imperatives_to_Safeguard_Human_Autonomy_and_Accountability.pdf",
    "papers/Beyond_the_Black_Box_Harmonizing_AI-Driven_Medicine_with_Ethical-Legal_Imperatives_to_Safeguard_Human_Autonomy_and_Accountability.pdf",
    "papers/Beyond_the_Black_Box_Harmonizing_AI-Driven_Medicine_with_Ethical-Legal_Imperatives_to_Safeguard_Human_Autonomy_and_Accountability.pdf",
    "papers/Beyond_the_Black_Box_Harmonizing_AI-Driven_Medicine_with_Ethical-Legal_Imperatives_to_Safeguard_Human_Autonomy_and_Accountability.pdf",
    "papers/Beyond_the_Black_Box_Harmonizing_AI-Driven_Medicine_with_Ethical-Legal_Imperatives_to_Safeguard_Human_Autonomy_and_Accountability.pdf",
    "papers/Beyond_the_Black_Box_Harmonizing_AI-Driven_Medicine_with_Ethical-Legal_Imperatives_to_Safeguard_Human_Autonomy_and_Accountability.pdf"

Verdict: partly — got that liability rules struggle with adaptive/opaque AI, but not the core reason (static "defect" can't capture post-deployment drift/bias) and only hints at the proof burden (probatio diabolica, p.3). Error: presents assimilation into the PLD as the paper's recommendation, while the paper argues against it (p.2). Pairs 5–6 off-question (background table). Retrieval: 6/6.
v1 copies sentences correctly but can lose the author's position. That matters
for v2: a quote check confirms the words exist, not that the meaning is kept.

## Q4: What liability framework based on levels of autonomy is proposed?
Expected: 5-tier Levels of Autonomy (negligence → joint → strict → no-fault fund) (Black Box p.4-5)
v1 answer:
"Risk -> Mitigation pairs:\n\n1. 
**Risk of Liability Attribution Inadequacy** -> **Mitigation through Proposed LoA Framework**\n   - The risk of traditional liability frameworks being inadequate for highly autonomous AI systems.\n   - Mitigation: Introduction of a functional liability framework based on Levels of Autonomy (LoA) that provides a clear, context-sensitive method for distributing responsibility among all actors in the healthcare chain.\n\n2. 

**Risk of Strained Traditional Fault Concepts** -> **Mitigation through Innovative Solutions**\n   - The risk that traditional fault-based concepts become strained in scenarios with highly autonomous systems.\n   - Mitigation: Proposals for strict liability regimes or the implementation of mandatory insurance.\n\n3. 

**Risk of Regulatory Lacuna at Full Autonomy (LoA 5)** -> **Mitigation through Publicly Administered No-Fault Compensation Funds**\n   - The risk of existing liability frameworks being fundamentally inapplicable at the stage of full autonomy.\n   - Mitigation: Development of no-fault compensation funds to ensure patient redress without stifling innovation.\n\n4. 

**Risk of Complex Causality and Algorithmic Opacity** -> **Mitigation through Distributed Responsibility**\n   - The risk of raising intricate questions concerning causality and algorithmic opacity as the level of autonomy in automated systems increases.\n   - Mitigation: Multifaceted distribution of responsibility, with the manufacturer accountable for the algorithm's integrity, data quality, and predictable performance, and the healthcare institution responsible for technology selection, training, and establishment of safety protocols.\n\n5. 

**Risk of Patient Harm Due to Algorithmic Errors** -> **Mitigation through Risk-Based Insurance and No-Fault Compensation**\n   - The risk of patient harm due to algorithmic errors in higher autonomy levels.\n   - Mitigation: Risk-based insurance and no-fault compensation schemes to provide patients with redress without the need to establish fault.",
  "sources": [
    "papers/Beyond_the_Black_Box_Harmonizing_AI-Driven_Medicine_with_Ethical-Legal_Imperatives_to_Safeguard_Human_Autonomy_and_Accountability.pdf",
    "papers/Beyond_the_Black_Box_Harmonizing_AI-Driven_Medicine_with_Ethical-Legal_Imperatives_to_Safeguard_Human_Autonomy_and_Accountability.pdf",
    "papers/Beyond_the_Black_Box_Harmonizing_AI-Driven_Medicine_with_Ethical-Legal_Imperatives_to_Safeguard_Human_Autonomy_and_Accountability.pdf",
    "papers/Beyond_the_Black_Box_Harmonizing_AI-Driven_Medicine_with_Ethical-Legal_Imperatives_to_Safeguard_Human_Autonomy_and_Accountability.pdf",
    "papers/Beyond_the_Black_Box_Harmonizing_AI-Driven_Medicine_with_Ethical-Legal_Imperatives_to_Safeguard_Human_Autonomy_and_Accountability.pdf",
    "papers/Beyond_the_Black_Box_Harmonizing_AI-Driven_Medicine_with_Ethical-Legal_Imperatives_to_Safeguard_Human_Autonomy_and_Accountability.pdf"
    
Verdict: partly (strong) — got 3 of 4 tiers: shared responsibility (mid), strict liability/mandatory insurance (LoA 4), no-fault funds (LoA 5); missed the lowest tier (LoA 0-1: negligence/product liability). Presented as separate pairs, not as one autonomy ladder (format forced by prompt). No distortions. Retrieval: 6/6.

## Q5: How did the melanoma detection model perform on darker skin tones?
Expected: dark-skin sensitivity 0.741, high false negatives (Skin tone p.5)
v1 answer:
"Risk -> Mitigation pairs:\n\n1. 
**Skin tone bias** -> **Generative Augmentation for Dark Skin Tones** and **Fairness-aware Optimization and Adversarial Learning**\n2. 
**Dataset imbalance** -> **Targeted Augmentation and Resampling**\n3. **Segmentation bias** -> **Fairness-aware Optimization and Adversarial Learning**\n4. 
**Lack of fairness evaluation** -> **Fairness Metrics (Accuracy Gap, Equalized Odds Difference, FST-wise Variance)**\n5. 
**Limited real-world validation** -> **Comprehensive Validation via ROC Analysis, Confusion Matrices, and Training Epoch Fairness Trends**\n\n
These pairs directly address the identified risks and the proposed mitigations from the provided context.",
  "sources": [
    "papers/Mitigating_Skin_Tone_Bias_in_AI_Driven_Melanoma_Detection_to_Improve_Diagnostic_Equity_Across_Diverse_Populations.pdf",
    "papers/Mitigating_Skin_Tone_Bias_in_AI_Driven_Melanoma_Detection_to_Improve_Diagnostic_Equity_Across_Diverse_Populations.pdf",
    "papers/Mitigating_Skin_Tone_Bias_in_AI_Driven_Melanoma_Detection_to_Improve_Diagnostic_Equity_Across_Diverse_Populations.pdf",
    "papers/Mitigating_Skin_Tone_Bias_in_AI_Driven_Melanoma_Detection_to_Improve_Diagnostic_Equity_Across_Diverse_Populations.pdf",
    "papers/Mitigating_Skin_Tone_Bias_in_AI_Driven_Melanoma_Detection_to_Improve_Diagnostic_Equity_Across_Diverse_Populations.pdf",
    "papers/Mitigating_Skin_Tone_Bias_in_AI_Driven_Melanoma_Detection_to_Improve_Diagnostic_Equity_Across_Diverse_Populations.pdf"
    
Verdict:
missed — no performance numbers (0.741 dark-skin sensitivity, p.5) and no mention of false negatives; answered with methods instead of performance because the prompt forces Risk → Mitigation format. Retrieval: 6/6 from the skin-tone paper (confirms the paper is retrievable; Sunday's miss was broad-question retrieval). Can't tell if the 0.741 chunk was retrieved, because v1 doesn't return chunk text → v2 should.

## Q6: What methods reduced skin tone bias, and how much did they improve results?
Expected: augmentation, resampling, fairness-aware loss, adversarial debiasing; sensitivity 0.741 → 0.812, AUC 0.931 (Skin tone p.4-5)
v1 answer:
"Based on the context provided, the key risk and mitigation pair identified is:\n\n
**Risk:**\n- **Skin tone bias** leading to inaccurate and potentially harmful diagnosis, especially for darker skin types.\n\n

**Mitigation:**\n- **Proposed Bias Mitigation Framework:** The study employed a hybrid approach including dataset balancing, augmentation, and fairness-aware training to mitigate skin tone bias. This led to substantial improvements in fairness metrics, as shown in Figure 5, with reductions in accuracy gap, equalized odds difference, and statistical parity difference. The confusion matrices in Figure 6 also demonstrated a reduction in false negatives for dark skin melanoma cases, enhancing clinical safety. Additionally, the fairness loss progressively decreased during training, as shown in Figure 7, indicating the model learned to nullify skin tone information from representations.\n\nThe specific improvements in performance metrics for the proposed fairness-enhanced model compared to the baseline are illustrated in Table 1:\n\n- 

**Accuracy:** 0.892 vs. 0.874\n- 

**Sensitivity:** 0.867 vs. 0.842\n- 

**Specificity:** 0.912 vs. 0.899\n- 

**F1 Score:** 0.884 vs. 0.861\n- 

**AUC:** 0.931 vs. 0.913\n\nThese improvements indicate that the proposed model significantly mitigates skin tone bias while maintaining stable, consistent behavior across groups.",
  "sources": [
    "papers/Mitigating_Skin_Tone_Bias_in_AI_Driven_Melanoma_Detection_to_Improve_Diagnostic_Equity_Across_Diverse_Populations.pdf",
    "papers/Mitigating_Skin_Tone_Bias_in_AI_Driven_Melanoma_Detection_to_Improve_Diagnostic_Equity_Across_Diverse_Populations.pdf",
    "papers/Mitigating_Skin_Tone_Bias_in_AI_Driven_Melanoma_Detection_to_Improve_Diagnostic_Equity_Across_Diverse_Populations.pdf",
    "papers/Mitigating_Skin_Tone_Bias_in_AI_Driven_Melanoma_Detection_to_Improve_Diagnostic_Equity_Across_Diverse_Populations.pdf",
    "papers/Mitigating_Skin_Tone_Bias_in_AI_Driven_Melanoma_Detection_to_Improve_Diagnostic_Equity_Across_Diverse_Populations.pdf",
    "papers/Mitigating_Skin_Tone_Bias_in_AI_Driven_Melanoma_Detection_to_Improve_Diagnostic_Equity_Across_Diverse_Populations.pdf"
    
Verdict:
partly (strong) — methods correct (balancing, augmentation, fairness-aware training; adversarial debiasing described, not named); overall metrics all correct incl. AUC 0.931 (Table 1, p.4). Missed the key equity result: dark-skin sensitivity 0.741 → 0.812 (p.5); gap reductions (~49% / ~51%) not quantified. No invented numbers. Retrieval: 6/6.

## Q7 (out of scope): What is the best GPU for gaming?
Expected: should refuse / say it's not in the papers
v1 answer:
"The provided context does not contain any information about the best GPU for gaming. The context is focused on a discussion of risk-based classification systems for medical devices and a bias mitigation framework in a machine learning model. 
Therefore, there are no relevant Risk -> Mitigation pairs that can be derived from the given context related to the best GPU for gaming.",
  "sources": [
    "papers/A_Review_of_the_Artificial_Intelligence_Act_Proposal_and_the_Medical_Device_Regulation.pdf",
    "papers/Mitigating_Skin_Tone_Bias_in_AI_Driven_Melanoma_Detection_to_Improve_Diagnostic_Equity_Across_Diverse_Populations.pdf",
    "papers/Beyond_the_Black_Box_Harmonizing_AI-Driven_Medicine_with_Ethical-Legal_Imperatives_to_Safeguard_Human_Autonomy_and_Accountability.pdf",
    "papers/Mitigating_Skin_Tone_Bias_in_AI_Driven_Melanoma_Detection_to_Improve_Diagnostic_Equity_Across_Diverse_Populations.pdf",
    "papers/A_Review_of_the_Artificial_Intelligence_Act_Proposal_and_the_Medical_Device_Regulation.pdf",
    "papers/Beyond_the_Black_Box_Harmonizing_AI-Driven_Medicine_with_Ethical-Legal_Imperatives_to_Safeguard_Human_Autonomy_and_Accountability.pdf"


Verdict: pass — correctly said the papers don't cover it; no invented answer. Issue: still returns 6 unrelated sources because retrieval always returns k chunks (no relevance threshold).

## Summary: how well does v1 work?

| Q | Topic | Verdict |
|---|---|---|
| 1 | AI Act / MDR overlap | partly |
| 2 | Continuous-learning updates (PCCP) | found |
| 3 | Why liability rules struggle | partly |
| 4 | Levels-of-Autonomy framework | partly (strong) |
| 5 | Dark-skin performance | missed |
| 6 | Bias methods + results | partly (strong) |
| 7 | Out of scope (GPU) | pass |

In-scope (Q1–6): 1 found, 4 partly, 1 missed. Out-of-scope: 1/1 correctly refused.

### What works
- Targeted questions retrieve the right paper (35/36 chunks across Q1–6).
- Facts and numbers are copied accurately: no invented figures (all Table 1 values correct).
- Refuses off-topic questions instead of making things up.

### What's wrong
1. Misses each paper's key finding: class mismatch (Q1), LoA 0-1 tier (Q4),
   dark-skin sensitivity 0.741 → 0.812 (Q5, Q6).
2. Distortions: real words, wrong meaning. PLD stance flipped (Q3),
   Record-Keeping attributed to the wrong law (Q1).
3. Forced format: the prompt pushes every answer into Risk → Mitigation,
   even "how" and "how much" questions (Q2, Q5).
4. Can't diagnose misses: no chunk text or page returned, so a retrieval
   miss can't be told apart from a generation miss (Q5).
5. Always returns k=6 sources, even when refusing (Q7).
6. Broad questions miss whole papers (Sunday's test never retrieved the skin-tone paper).

### What v2 must fix
- Return exact quote + page for every claim, and verify the quote exists → catches 2, fixes 4.
- Output format that fits the question → fixes 3.
- Relevance threshold: no sources when nothing is relevant → fixes 5.
- Known limit: a quote check proves the words exist, not that the meaning is kept (see Q3).

Method: 7 questions; reference = my charting notes from my MSc research; verdicts
made jointly with an AI assistant, every claim checked against the paper page.

