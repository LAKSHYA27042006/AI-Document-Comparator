import pytesseract

from pdf2image import (
    convert_from_path
)

pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Users\lakshya.sampath\AppData\Local\Programs\Tesseract-OCR\tesseract.exe"
)


def extract_scanned_pdf(pdf_path):

    pages = convert_from_path(
        pdf_path,
        poppler_path=r"C:\poppler\Library\bin"
    )

    text = ""

    for page in pages:
        try:
            text += pytesseract.image_to_string(page)

        except Exception as e:
            print(
            f"OCR Error: {e}"
        )

        continue

        text += "\n"

    return text