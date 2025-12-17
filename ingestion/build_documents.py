import os
import json
import pandas as pd

DOCS_OUTPUT = "ingestion/documents.json"

def build_documents():
    documents = []

    # TEXT
    with open("ingestion/text_output.txt", encoding="utf-8") as f:
        content = f.read()
        documents.append({
            "type": "text",
            "source": "pdf",
            "content": content
        })

    # TABLES
    tables_dir = "ingestion/tables"
    for file in os.listdir(tables_dir):
        df = pd.read_csv(os.path.join(tables_dir, file))
        documents.append({
            "type": "table",
            "source": file,
            "content": df.to_string(index=False)
        })

    # OCR TEXT
    ocr_dir = "ingestion/images_ocr"
    for file in os.listdir(ocr_dir):
        if file.endswith(".txt"):
            with open(os.path.join(ocr_dir, file), encoding="utf-8") as f:
                documents.append({
                    "type": "image_ocr",
                    "source": file,
                    "content": f.read()
                })

    with open(DOCS_OUTPUT, "w", encoding="utf-8") as f:
        json.dump(documents, f, indent=2)

    print(f"[OK] Unified documents saved to {DOCS_OUTPUT}")

if __name__ == "__main__":
    build_documents()
