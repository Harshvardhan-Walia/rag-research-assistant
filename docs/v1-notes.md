# v1 notes — how the naive RAG baseline works

## Flow
ingest.py (run once) → chroma_db/ → query.py (terminal test) or app.py (API)
- ingest = WRITES to the database (once)
- query / app = READ from the database (every question)

## Key terms
- Chunk: a piece of text from a paper
- Embedding: the process of turning text into numbers
- Vector: the result, a list of numbers representing the meaning of a chunk
- Papers are chunked, embedded and stored. The question is only embedded,
  at the moment it's asked, and compared against the stored vectors.

## ingest.py
Loads the PDFs page by page (PyPDFLoader, one Document per page with
metadata: source + page, page starts at 0), splits them into chunks
(RecursiveCharacterTextSplitter: max 1000 characters, 150 overlap),
embeds each chunk with nomic-embed-text via Ollama and stores
vector + text + metadata in chroma_db/.
- Overlap: the next chunk starts ~150 characters before the last one ended,
  so sentences on a boundary stay whole in at least one chunk.
- Chunks keep their page's metadata and never cross pages.

## query.py
Has a fixed question. Embeds it, retrieves the 6 closest chunks (k=6) from
chroma_db, labels each with its source, puts them into a prompt that tells
the LLM to only use that context, and prints the answer (qwen2.5:7b).

## app.py
Same as query.py, but as a FastAPI web API: any question sent to POST /ask
gets retrieve → prompt → LLM, and returns the answer + sources as JSON.
Difference: app.py does NOT label chunks with their source in the prompt.

## Settings (knobs)
- k = 6 (chunks per answer)
- chunk_size = 1000, chunk_overlap = 150
- Embedding model: nomic-embed-text (must be the same in ingest and app)
- LLM: qwen2.5:7b
- Prompt wording

## Weaknesses → v2

### Trust (the main v2 problem)
- Answers are never checked against the papers. "Do not invent" is only a request
  in the prompt, so the model can still hallucinate.
- - Answers are free text, not structured, so they can't be checked automatically.
- Sources show only the filename: no page number, no quote.
- app.py's prompt doesn't label chunks with their source.

### Retrieval
- Sources repeat: one entry per chunk (k=6), not per paper.
- k, chunk size and overlap are defaults, never tuned or tested.
- Possible duplicate chunks if ingest.py was run more than once (check with check_db.py).

### Quality measurement
- No evaluation: no test questions, no scores.

### Robustness
- No error handling: if Ollama isn't running, /ask fails.
- PDF text extraction can garble two-column layouts, hyphenation and symbols.
- ingest only finds lowercase ".pdf" files.
- First answer is slow (model loads on the first request).

### Maintenance
- Chroma import from langchain_community is deprecated → switch to langchain_chroma.
