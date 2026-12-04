from collections import Counter
from langchain_ollama import OllamaEmbeddings
from langchain_community.vectorstores import Chroma

db = Chroma(persist_directory="chroma_db",
            embedding_function=OllamaEmbeddings(model="nomic-embed-text"))

data = db.get(include=["metadatas", "documents"])

print("Total chunks:", len(data["ids"]))
print("Unique chunk texts:", len(set(data["documents"])))
print("\nChunks per source file:")
for source, count in Counter(m.get("source") for m in data["metadatas"]).items():
    print(f"  {count:4d}  {source}")

print("\nExample metadata:", data["metadatas"][0])
