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