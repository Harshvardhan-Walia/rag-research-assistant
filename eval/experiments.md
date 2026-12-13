# v1.1 experiment log

## Exp 0: Baseline, Q5 (dark-skin performance), k=6
Retrieved pages: 3, 3, 6, 2, 4, 1 (all from the skin-tone paper)

| Fact (from Expected line) | In the 6 pages? | In the answer? | Miss type |
|---|---|---|---|
| Dark-skin sensitivity 0.741 (p.5) | No | No |Retrieval Miss |
| High false negatives (p.5) | No | No |Retrieval miss |
| Dark-skin sensitivity +7.1% (p.1) | Yes | No |Generation Miss|

What I learned:
- Retrieval: page 5 (the results table with 0.741 and the false negatives) was not in the top 6 chunks, so the LLM never saw it. Hypothesis: a bigger k might include it, or the table text embeds poorly. Test next with k=10.
- Generation: the abstract (p.1) said "+7.1% dark-skin sensitivity", but the answer left it out, probably because the prompt forces every answer into Risk → Mitigation pairs.
## Exp 1: Q5 with k=10

Retrieved pages: 3, 3, 6, 2, 4, 1, 1, 5, 1, 3
Result: page 5 appears (#8, score 0.493), but it's the wrong chunk (McNemar text + IEEE footer). The 0.741 table chunk is still not retrieved.

Conclusion: Hypothesis of a bigger k will get the actual retrieval turned to be false when checked with k=10 the chunk did get the 5th page but it did not get the needed one.
Also noticed: The chunk picked up the footer of the page so for v1.1/v2 we can clean that up so that the chunking is better.

## Exp 2: Q5 reworded in the paper's words, k=6

Query: "baseline sensitivity for dark skin FST V-VI"
Retrieved pages: 4, 5, 5, 3, 6, 4

Result: both page-5 chunks contain 0.741 (Table 2 + the sentence), ranked #2 and #3.

Conclusion: Just by using the smaller k value of 6 but changing the wording of the question to match that of the paper the retrival of the page 5 was a success getting it twice in the top 3 chunks. This shows that the retrieval can work better with better questions but on this particular experiment I had to use the same wording as of the paper which defeats the making of the project to some degree cause not all the questions asked can be spot on. 

Next: the system should rewrite the user's question itself (query translation, e.g. Multi-Query or HyDE), so users don't need the paper's exact words.


## Exp 3: Q1 (AI Act/MDR overlap), original vs paper wording, k=6

Original wording → pages 3, 6 (reference list, junk), 3, 5, 5, 2 (Black Box): got overlap + terminology, no class mismatch (retrieval miss).

Paper wording ("...does not change the MDR device class, Class I") → class-mismatch chunks at #1 (0.335) and #2 (0.366).
Conclusion: So the fact remains the same that the retrieval works but only when the question is to the point and as per whats already written in the papers.

Which is retrieval in a sense but not as I want it to be because its alright to check whether whats already answered is actually there but not when the answer is unknown and I want it to be such that the answer is unknown and it helps to identify it properly.
Next: make the system rewrite the user's question itself (query translation: Multi-Query / HyDE), and remove reference-list + footer chunks at ingestion.

## Exp 4 – Multi-Query (naive rewrite)

Question: Will the Naive-rag perform better with multi-query where we ask the LLM to make similar questions from the given one and retrieve using those too?
Method:  LLM created 3 questions that were similar to the one asked using the value of k=4.
Rewrites used: 
How did the melanoma detection model's performance vary for darker skin tones?

In what manner did the melanoma detection model exhibit its accuracy when applied to darker skin tones?

What was the melanoma detection model's efficacy in identifying melanoma in individuals with darker skin tones?

Result: All results came from the skin-tone paper
(Mitigating_Skin_Tone_Bias_in_AI_Driven_Melanoma_Detection...).
Query 1 returned pages 3, 3, 6, 2 (scores 0.397–0.436).
Queries 2–4 added 0 new chunks; every chunk they found was already in `seen`.

Page 5 found?: No. The page 5 results chunk (the one with the 0.741 dark-skin sensitivity, found in Exp 2) was not retrieved.

Why it failed: The 3 rewrites changed style, not vocabulary. Retrieval uses embedding similarity, so the query needs words close to the paper's own wording. None of the rewrites used "sensitivity", "Fitzpatrick" or "FST", so they matched the same chunks as the original.
Next: Try HyDE: ask the LLM to write a short hypothetical answer paragraph (like a results section), then search with that paragraph. It should naturally use the paper's vocabulary.

## Exp 5 – HyDE (hypothetical answer paragraph)

Question: Testing whether I can get better retrieval if, instead of multiple queries, HyDE is used to make a paragraph mimicking a real research paper, and that paragraph is used to search the database.

Method: The prompt asked the LLM to write a short paragraph (4 to 5 lines) answering the question like a research paper's results section. I searched with that paragraph instead of the question, k=6 and then k=12.

HyDE text: run 1 (k=6) used "sensitivity", "precision". Run 2 (k=12) used "AUC-ROC".
Caveat: run 1 may have been regenerated before the k=6 search, because the invoke cell was re-run.

run 1 - The melanoma detection model demonstrated varying performance levels across different skin tones. On darker skin tones, the model's accuracy slightly decreased compared to lighter skin tones, with a sensitivity reduction of approximately 8%. This outcome underscores the need for further refinement and diversification of training datasets to enhance the model's ability to accurately detect melanomas in various skin types. Additionally, the model's precision remained relatively stable, suggesting that while the false positive rate did not increase significantly, there was a notable decline in the model's ability to correctly identify melanomas. These findings highlight the critical importance of inclusive data collection and advanced algorithmic adjustments to ensure equitable performance across all skin tones.

run 2 - The melanoma detection model exhibited varying performance across different skin tones, with a notable decrease in accuracy when tested on darker skin tones compared to lighter skin tones. Specifically, the area under the receiver operating characteristic curve (AUC-ROC) dropped by approximately 15% when evaluated on a diverse dataset containing a significant proportion of darker skin tones. These results suggest that the current model may benefit from additional training data from a more representative sample of skin tones to improve its generalizability and accuracy across various skin types. Further research is warranted to address potential biases and enhance the model's performance on underrepresented populations.

Result: k=6 → pages 2, 6, 3, 2, 3, 1
        k=12 → pages 1, 2, 3, 6 only

Page 5 found?: No. Page 5 wasn't found even when k was increased from 6 to 12. Page 5 needs specific wording that HyDE didn't produce, so it stayed unretrieved.

New chunks vs baseline?: Yes, HyDE did find different things: two page-2 chunks (the baseline had one), and page 4 dropped out.

Why it failed: Domain knowledge. Words like "Fitzpatrick" and "FST" are niche terms that are rarely used outside the healthcare field, so a general LLM doesn't produce them. A specialised HyDE could be the next step.

Also noted: The LLM invents numbers (e.g. "~8%", "~15%"). That's okay for HyDE, because the paragraph is only used as a search query and is never shown in the answer. Each run also gives a different paragraph, so the exact one used needs to be logged.

Next: Domain-aware HyDE prompt (ask the LLM to use the terminology a dermatology paper would use).

## Exp 6 – Domain-aware HyDE (dermatology terminology)

Question: Tests whether HyDE works better in the healthcare domain if the LLM is told to write its hypothetical results paragraph in dermatology terminology.

Method:        Same as Exp 5, plus one instruction: "Use the terminology a dermatology research paper would use." Prompt asked for 4 to 5 sentences. Searched with the paragraph, k=6 and k=12.

HyDE text (used for both searches):
In the evaluation of the melanoma detection model on darker skin tones, the performance metrics revealed notable variations when compared to previous assessments on lighter skin populations. Specifically, the area under the receiver operating characteristic curve (AUC-ROC) achieved a value of 0.85, indicating a moderate to good discriminatory ability, though this was slightly lower than the AUC-ROC of 0.89 observed in a lighter-skinned cohort. Sensitivity and specificity also showed some disparity, with sensitivity for detecting melanoma in darker skin tones reported at 80%, whereas specificity was 75%, suggesting a potential trade-off between false positives and false negatives. These findings underscore the importance of developing and validating algorithms that are robust across diverse skin phototypes to ensure equitable diagnosis and treatment outcomes in dermatological practices. Further research is warranted to explore the underlying factors contributing to these observed differences and to improve the model's accuracy and reliability for a broader patient population.

Domain words used: sensitivity, specificity, AUC-ROC, false positives/negatives, skin phototypes. NOT used: Fitzpatrick, FST.

Result:        k=6  → pages 3, 6, 6, 2, 1, 2
               k=12 → pages 3, 6, 6, 2, 1, 2, 3, 6, 1, 1, 2, 2
               Same scores in the k=6 and k=12 top 6 confirm the same paragraph was used.

Page 5 found?: No, not at k=6 or k=12.

Note:          The generate cell was re-run, so 3 different paragraphs were produced; the one above is the one used for both searches.

Why it failed: The prompt got closer but it failed due to the same reasons as before the RAG works better when it knows the specificity of the words used in the paper to retrieve them properly. 

Pattern so far: Retrieval is word-specific. Exp 4, 5 and 6 all missed page 5, while Exp 2's short hand-typed query with "FST V-VI" found it. So the system relies on knowing the paper's exact words in advance, instead of taking a normal question and finding the answer. A second possible cause: the page 5 chunk is mostly a table, which may embed poorly. Exp 7 will check this.

Next:          Exp 7: inspect the page 5 chunk text directly, to decide between cleaning tables at ingestion and adding keyword search.

## Exp 7 – Inspecting the page 5 chunks + summary test

Question:      What's making the page 5 chunk so hard to track and get into the retrieval?

Method:         db.get(where={"page_label": "5"}), kept only chunks with "Skin_Tone" in the source.
                Embedded 4 texts with nomic-embed-text (768 dims) and measured squared L2 distance
                to the Q5 question with my own dist() function.

### Part A – What's in the page 5 chunks (4 chunks)
Chunk 1:        This mainly consists of evaluation of different models (Table 2). 0.741 appears in it
                under sensitivity for the Dark (FST V-VI) row, and once more in the sentence
                "especially for dark skin subjects (sensitivity=0.741)".
Chunk 2:        Repeats that sentence from chunk 1 because of chunk overlap. Also says the framework
                "improves dark skin sensitivity by +7.1%", plus Table 3 (fairness metrics before vs after).
Chunk 3:        Summaries of Figures 5, 6 and 7, which are potentially useful. It includes an expected
                Q5 fact: "Dark skin melanoma cases show a high false negative rate in the baseline".
Chunk 4:        Mostly junk, for 2 reasons: it starts abruptly without any context, and it has the footer
                problem (IEEE and University of Plymouth footer, dates and such details) which is not
                useful for any retrieval.

### Part B – Summary test
Prediction:     The summary score can be closer to the question but not with a huge margin
                because of the evaluating nature.

Summary used:   "Comparing skin tone groups, sensitivity (a score between 0 and 1) was highest for light
                skin (FST I-III) at 0.879. For dark skin (FST V-VI, darker skin tones), the baseline model
                had the lowest sensitivity at 0.741, which the improved model raised to 0.812, the biggest
                difference of all groups."

Distances to the question (lower = closer):
  Winner (current #1, lighting/camera chunk):  0.397
  Summary (hand-written):                      0.444
  Page 5 chunk 1 (Table 2):                    0.617

Sanity check:   my dist() gave 0.3968 for the winner = the same score Chroma gave the #1 result.

Current top 6 for Q5:  p3 0.397 | p3 0.408 | p6 0.431 | p2 0.436 | p4 0.448 | p1 0.469
With the summary:      it would rank #5 (between 0.436 and 0.448), page 1 drops out.

Prediction right?:  No, my prediction was wrong, but the experiment was a success. Turning the table into a
                    readable summary brought the distance down from 0.617 to 0.444, which would place the
                    summary 5th in the top 6 chunks.

### Why page 5 is never retrieved (my 3 reasons)
1. Keywords:          It's not necessary that the user knows the super technical words written in the papers.
                      Moreover, even if they know them, it's impossible to predict the wording used in a paper
                      before opening it.
2. Table formatting:  Broken numbers and rows just make the vector stray further away from the meaning, which
                      takes it away from the question asked and makes it hard to retrieve.
3. Evaluation / dilution: Most of the chunk is a tabular comparison of models, so the one dark-skin sentence gets
                      averaged away in the chunk's single vector. Written in plain English, the same facts carry
                      much more semantic meaning, and a proper summary is easier to match than the evaluation table.

Why the winner still beats the summary: Looked at closely, this chunk talks about camera quality, lighting and
                      other related things, which are less technical and further from the domain-specific words in
                      the results. Its general wording sits closer to the question than what's actually needed.
                      This proves that a smaller score doesn't mean the content is what's required.

### Conclusion + next
Fix for v1.1:   Messy format is a bigger enemy than I previously thought, so fixing the format can be the bigger
                change: (1) remove footers/junk chunks at ingestion, (2) have an LLM write a plain-English summary
                of each table to use for search, (3) keep the raw table text for answering, so numbers stay exact.
Limit:          The summary was hand-written by me knowing the question. Domain HyDE did not find page 5 in Exp 6,
                so the real fix is an LLM writing table summaries at ingestion, without ever seeing the question.
Next:           The format fix, because it will improve the quality of every newer version.
Pivot (4 Dec): v1.1 closed as an experiment phase (Exp 0–7). Query translation dropped after Exp 4–6; the ingestion fix from Exp 7 moves to v6. Next release: v2, the tool-calling agent

## Exp 8a – Agent on a broad question
Question: "What are the risks and its mitigation that are mentioned in the healthcare research papers"

Queries Gemini wrote (11 searches):

risks and mitigation strategies in AI medical devices healthcare (k=10)
skin tone bias melanoma detection risks mitigation (k=10)
legal liability AI medicine risks mitigation EU AI Act MDR (k=10)
challenges development life cycle continuous learning transparency conflicting terminology AIA MDR (k=10)
informed consent human oversight black box liability risk-sharing no-fault compensation (k=10)
preprocessing targeted augmentation resampling fairness aware loss adversarial debiasing melanoma (k=10)
continuous learning AI models transparency risk management system AIA MDR (k=10)
explainable AI de-skilling patient autonomy informed consent Data Act cybersecurity (k=10)
C. Transparency explainability black box AIA MDR SaMD (k=6)
preprocessing skin tone clustering artifacts generative augmentation limitations melanoma (k=6)
LoA 0-1 LoA 2-3 LoA 4 LoA 5 liability distribution developer institution clinician (k=6)
What I noticed: I noticed that the quality of the work has been exponentially better(not evaluated needs more proof) than that of v1. Could gemini be the reason of it? or is it the way agent call works?

Two things changed (model + agent loop), so I can't tell yet which caused it. Test separately in v3.

## Exp 8b – Agent on Q5, first attempt (6 Dec)
Question:   "How did the melanoma detection model perform on darker skin tones?"
Result:     1 search: 'melanoma detection model performance darker skin tones' (k=5) → pages 3, 2, 3, 4, 6. No page 5.
            The run then hung: the free-tier limit of 20 requests/day had been reached (the SDK retries for up to 1 hour).
Original conclusion: "the model didn't search again".
Correction(13 Dec): The conclusion was wrong. The run was cut off by the rate limit right after the first search, before the model could see the results and decide what to do next. So it never got the chance to search again. 
Exp 8c shows that when it isn't blocked, the model does search again, and it picks up the paper's wording from its first results to improve the next search.
## Exp 8c – Agent on Q5 with a round cap (13 Dec, on the MacBook)
Question:   Same as 8b.
Setup:      Same agent + round cap (MAX_ROUNDS = 5, stop message if hit). Ran on the MacBook.
Prediction: None (unplanned run).
Searches Gemini wrote:
  1. melanoma detection model performance darker skin tones (k=5)                                → pages 3, 2, 3, 4, 6
  2. results sensitivity AUC dark skin baseline debiased confusion matrix (k=6)                    → pages 6, 6, 5, 4, 5, 5
  3. Table 1 overall accuracy AUC p = 0.018 statistical significance dark skin (k=4)              → pages 6, 5, 5, 5
  4. Fitzpatrick melanoma skin tone bias performance (k=4)                                         → pages 2, 1, 3, 3
Page 5 found?: Yes, first in search 2.
Answer included: dark-skin sensitivity 0.741 → 0.812, Table 2 (all groups), Table 3 fairness metrics, high false negatives.
Why it worked:After the first search, the model read the results and picked up the paper's own wording (sensitivity, AUC, confusion matrix, baseline), then used it in its next searches. Proof:
search 3 contains "p = 0.018", a number it could only have read in the results of search 2. This
fixes a major gap from v1: the hyper-niche words (Fitzpatrick, FST) that a normal user wouldn't
know. Exp 4–6 rewrote the query once, before seeing any results, so they could never learn the
paper's words. (The stronger model may also help; still confounded.)

To verify on p.6: p = 0.018; ANOVA F = 5.74, p = 0.004; Table 4 (CNN 0.74/0.91, FairDisCo 0.78/0.92, proposed 0.81/0.93); "StyleGAN".
Limits:     One run only (LLM output varies; repeat 2–3 times). Still confounded (model + loop).
Next:       Verify p.6 → repeat runs → grounding instruction → sources list.