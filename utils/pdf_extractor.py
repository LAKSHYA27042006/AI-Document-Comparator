import fitz

from utils.ocr_extractor import (
    extract_scanned_pdf
)


def extract_text(pdf_path):

    doc = fitz.open(pdf_path)

    full_text = ""

    for page in doc:

        blocks = page.get_text("blocks")

        blocks = sorted(
            blocks,
            key=lambda b: (b[1], b[0])
        )

        for block in blocks:

            text = block[4].strip()

            if text:

                full_text += text + "\n"

    doc.close()

    # If very little text found,
    # assume scanned PDF and trigger OCR

    if len(full_text.strip()) < 100:

        print(
            "OCR Triggered"
        )

        return extract_scanned_pdf(
            pdf_path
        )

    return full_text