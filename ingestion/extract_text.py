import pdfplumber
import os
import logging
logging.getLogger("pdfminer").setLevel(logging.ERROR)

PDF_PATH = "data/qatar.pdf"
OUTPUT_PATH = "ingestion/text_output.txt"

def extract_text():
    all_text = []
    with pdfplumber.open(PDF_PATH) as pdf:
        for page_num, page in enumerate(pdf.pages, start=1):
            text = page.extract_text()
            if text:
                all_text.append(f"\n--- Page {page_num} ---\n")
                all_text.append(text)

    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(all_text))

    print(f"[OK] Text extracted to {OUTPUT_PATH}")

if __name__ == "__main__":
    extract_text()
