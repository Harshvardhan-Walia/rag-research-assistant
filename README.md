# RAG Research Assistant

## What it is
A local RAG (Retrieval-Augmented Generation) tool that reads research papers and pulls out the **risks of AI in medical devices** and the **mitigations** the papers propose.

## What it does
1. Reads PDFs and splits them into small chunks
2. Turns each chunk into a vector (`nomic-embed-text`) and stores it in Chroma
3. When you ask a question, finds the 6 most relevant chunks
4. Sends those chunks to a local LLM (`qwen2.5:7b` via Ollama), which answers as **Risk → Mitigation** pairs, with the source papers listed
5. Served as an API with FastAPI (`POST /ask`)

## Why I'm building this
Reviewing literature by hand means reading every paper and pulling out each risk and mitigation manually. This project explores how far RAG can automate that, and it's my hands-on way of learning RAG, from a naive baseline up to more advanced techniques.

## How to run
```bash
ollama pull nomic-embed-text && ollama pull qwen2.5:7b
pip install -r requirements.txt
# put your PDFs in a papers/ folder (not included: copyright)
python ingest.py
uvicorn app:app
```
Then open http://127.0.0.1:8000/docs to ask questions.

## Limitations (v1)
- **Naive RAG:** a basic retrieve-then-answer pipeline with no advanced retrieval techniques.
- **Small local LLM:** a 7B model running on a home GPU; less capable than large hosted models.
- **No API models:** everything is local, so no paid services, but also no access to stronger models.
- **Misses papers:** it only takes the 6 most similar chunks, so relevant papers can be left out (in testing, 1 of 3 papers was never retrieved).
- **No fact-checking:** the model is *told* to use only the papers, but nothing checks that it did. Some risk–mitigation pairs are linked by the model itself.
- **Weak citations:** it lists which papers were retrieved, not which paper each risk came from.

## Roadmap

**Done**
- **v1:** naive RAG baseline (this code)
- **Evaluation:** 7 questions checked against my MSc research notes (`eval/v1_check.md`)
- **8 retrieval experiments** (`eval/experiments.md`): a key result was never retrieved because
  table chunks dilute embeddings; a plain-English summary of the table moved it into the top 6
- **v2 prototype** (`v2_dev.ipynb`): a tool-calling agent (Gemini API) that calls `search_papers`
  itself and writes its own queries. It found the previously missed result in 4/4 runs by reusing
  the paper's wording from its first search. Includes a round-cap guardrail.

**In progress (v2)**
- **Citation checking:** the LLM gives an exact quote + page for each claim, and code checks that
  the quote really is on that page
- **Grounding:** answer only from the papers, and say so when they don't contain the answer
- Move the agent from the notebook into `agent.py`

**Next**
- **v3:** automated evaluation (questions + expected pages in JSON, a script comparing versions)
- **v4:** Streamlit demo
- **v5:** Docker, cloud deployment and CI
- **v6:** ingestion fix (remove footers/junk chunks, summarise tables for search)
