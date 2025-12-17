import faiss
import json
import numpy as np
import os
from embedder import Embedder

CHUNKS_PATH = "ingestion/chunks.json"
INDEX_PATH = "embeddings/faiss.index"
META_PATH = "embeddings/metadata.json"

def build_faiss_index():
    with open(CHUNKS_PATH, encoding="utf-8") as f:
        chunks = json.load(f)

    texts = [c["content"] for c in chunks]
    metadata = [c["metadata"] for c in chunks]

    embedder = Embedder()
    embeddings = embedder.embed(texts)

    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(np.array(embeddings).astype("float32"))

    faiss.write_index(index, INDEX_PATH)

    with open(META_PATH, "w", encoding="utf-8") as f:
        json.dump(
            [{"content": t, "metadata": m} for t, m in zip(texts, metadata)],
            f,
            indent=2
        )

    print(f"[OK] FAISS index built with {len(texts)} vectors")

if __name__ == "__main__":
    build_faiss_index()
