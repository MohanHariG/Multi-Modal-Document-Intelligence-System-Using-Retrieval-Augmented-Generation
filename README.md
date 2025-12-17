# Multi-Modal-Document-Intelligence-System-Using-Retrieval-Augmented-Generation

## Overview
This project implements a **Multi-Modal Retrieval-Augmented Generation (RAG) Question Answering system** designed to answer questions from complex, real-world documents such as financial and policy reports.

The system is built using the **IMF Qatar 2024 Article IV Report**, which contains dense text, structured tables, charts, and figures. The pipeline demonstrates how modern LLM-based systems can handle multi-modal documents beyond plain text.

---

## Key Features
- **Multi-modal ingestion**: Handles text, tables, and OCR-ready images from PDFs
- **Smart chunking**: Word-aware chunking with overlap and table-preserving strategy
- **Vector-based retrieval**: FAISS index with sentence-transformer embeddings
- **Grounded QA**: Answers generated strictly from retrieved document context
- **Source attribution**: Every answer includes document sources
- **Interactive demo**: Streamlit-based QA interface

---

## System Architecture
PDF Document
|
v
Ingestion Layer

(text / tables / OCR)

|
v
Chunking + Metadata

|
v
Embedding Model

(Sentence Transformers)

|
v
FAISS Vector Store

|
v
Retriever

|
v

QA Layer

|
v
Streamlit UI



---

## Tech Stack
- **Python 3.10+**
- **pdfplumber** – PDF text and table extraction
- **pytesseract + Pillow** – OCR support for image-based PDFs
- **sentence-transformers** – Semantic embeddings
- **FAISS** – Vector similarity search
- **Streamlit** – Demo application UI

---

## Project Structure


big-air-lab-rag/

│
├── data/ # Input PDF

├── ingestion/ # Text, table, OCR extraction + chunking

├── embeddings/ # Embedding model + FAISS index

├── rag/ # Retriever and QA logic

├── app.py # Streamlit demo app

├── requirements.txt

└── README.md


---

## How to Run the Project

### 1. Setup Environment
```bash
python -m venv venv
venv\Scripts\activate   # Windows
pip install -r requirements.txt
```

2. Run Ingestion & Indexing
python ingestion/extract_text.py
python ingestion/extract_tables.py
python ingestion/extract_images_ocr.py
python ingestion/build_documents.py
python ingestion/chunk_documents.py
python embeddings/vector_store.py

3. Launch Demo App
streamlit run app.py

- Example Questions

* What are the key risks to Qatar’s economic outlook?
* How is Qatar’s fiscal position expected to evolve?
* What role does LNG expansion play in medium-term growth?

### Design Choices & Observations

- OCR is included to support scanned documents; the IMF report is a digital-native PDF, so OCR is not required for this dataset.
- Tables are preserved as atomic chunks to avoid breaking structured numerical data.
- A lightweight summarization layer improves answer readability without introducing hallucinations.
- Limitations & Future Enhancements
- Answers are extractive and summarization-based (no generative LLM used)
- Cross-modal reranking and hybrid search can further improve retrieval
- Evaluation dashboard and latency metrics can be added
- Support for additional document formats (DOCX, HTML)

### Conclusion
This project demonstrates a practical and scalable approach to building multi-modal document intelligence systems, focusing on accuracy, faithfulness, and real-world usability rather than model complexity.

