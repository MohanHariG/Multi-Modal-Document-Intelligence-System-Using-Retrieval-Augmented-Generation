import pdfplumber
import os
import pandas as pd
import logging
logging.getLogger("pdfminer").setLevel(logging.ERROR)

PDF_PATH = "data/qatar.pdf"
OUTPUT_DIR = "ingestion/tables"

os.makedirs(OUTPUT_DIR, exist_ok=True)

def extract_tables():
    table_count = 0

    with pdfplumber.open(PDF_PATH) as pdf:
        for page_num, page in enumerate(pdf.pages, start=1):
            tables = page.extract_tables()
            for table in tables:
                df = pd.DataFrame(table)
                filename = f"table_page_{page_num}_{table_count}.csv"
                df.to_csv(os.path.join(OUTPUT_DIR, filename), index=False)
                table_count += 1

    print(f"[OK] Extracted {table_count} tables into {OUTPUT_DIR}/")

if __name__ == "__main__":
    extract_tables()
