import pdfplumber
import pytesseract
from PIL import Image
import os
import logging
logging.getLogger("pdfminer").setLevel(logging.ERROR)

PDF_PATH = "data/qatar.pdf"
OUTPUT_DIR = "ingestion/images_ocr"

os.makedirs(OUTPUT_DIR, exist_ok=True)

def extract_images_and_ocr():
    image_count = 0

    with pdfplumber.open(PDF_PATH) as pdf:
        for page_num, page in enumerate(pdf.pages, start=1):
            images = page.images
            for img in images:
                try:
                    x0, top, x1, bottom = img["x0"], img["top"], img["x1"], img["bottom"]
                    cropped = page.crop((x0, top, x1, bottom))
                    pil_img = cropped.to_image(resolution=300).original

                    image_path = os.path.join(
                        OUTPUT_DIR, f"page_{page_num}_img_{image_count}.png"
                    )
                    pil_img.save(image_path)

                    ocr_text = pytesseract.image_to_string(pil_img)

                    text_path = image_path.replace(".png", ".txt")
                    with open(text_path, "w", encoding="utf-8") as f:
                        f.write(ocr_text)

                    image_count += 1
                except Exception as e:
                    continue

    print(f"[OK] Extracted {image_count} images with OCR")

if __name__ == "__main__":
    extract_images_and_ocr()
