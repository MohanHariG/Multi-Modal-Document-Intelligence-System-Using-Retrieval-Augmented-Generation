import json
import os
import re

INPUT_PATH = "ingestion/documents.json"
OUTPUT_PATH = "ingestion/chunks.json"

CHUNK_SIZE = 500   # characters
CHUNK_OVERLAP = 100

def clean_text(text):
    text = re.sub(r"\s+", " ", text)
    return text.strip()

def chunk_text(text, metadata):
    chunks = []
    words = text.split()
    current_chunk = []
    current_length = 0

    for word in words:
        current_chunk.append(word)
        current_length += len(word) + 1

        if current_length >= CHUNK_SIZE:
            chunks.append({
                "content": clean_text(" ".join(current_chunk)),
                "metadata": metadata
            })
            # overlap using last N words
            current_chunk = current_chunk[-20:]
            current_length = sum(len(w) + 1 for w in current_chunk)

    if current_chunk:
        chunks.append({
            "content": clean_text(" ".join(current_chunk)),
            "metadata": metadata
        })

    return chunks


def build_chunks():
    with open(INPUT_PATH, encoding="utf-8") as f:
        documents = json.load(f)

    all_chunks = []

    for doc in documents:
        doc_type = doc["type"]
        source = doc["source"]
        content = doc["content"]

        metadata = {
            "type": doc_type,
            "source": source
        }

        # Tables should stay whole (better retrieval)
        if doc_type == "table":
            all_chunks.append({
                "content": clean_text(content),
                "metadata": metadata
            })
        else:
            chunks = chunk_text(content, metadata)
            all_chunks.extend(chunks)

    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        json.dump(all_chunks, f, indent=2)

    print(f"[OK] Created {len(all_chunks)} chunks → {OUTPUT_PATH}")

if __name__ == "__main__":
    build_chunks()
