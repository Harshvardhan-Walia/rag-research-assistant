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

Page 5 found?: No. The page 5 results chunk (score 0.741 in Exp 3) was not retrieved.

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