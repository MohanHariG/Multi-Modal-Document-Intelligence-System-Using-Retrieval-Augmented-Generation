import faiss
import json
import numpy as np
from sentence_transformers import SentenceTransformer

INDEX_PATH = "embeddings/faiss.index"
META_PATH = "embeddings/metadata.json"

class Retriever:
    def __init__(self, top_k=5):
        self.top_k = top_k
        self.model = SentenceTransformer("all-MiniLM-L6-v2")

        self.index = faiss.read_index(INDEX_PATH)
        with open(META_PATH, encoding="utf-8") as f:
            self.metadata = json.load(f)

    def retrieve(self, query):
        query_embedding = self.model.encode([query])
        distances, indices = self.index.search(
            np.array(query_embedding).astype("float32"),
            self.top_k
        )

        results = []
        for idx in indices[0]:
            results.append(self.metadata[idx])

        return results
