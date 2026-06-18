from docx import Document
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)
from reportlab.lib.styles import getSampleStyleSheet

import tempfile


def generate_docx(report):

    document = Document()

    document.add_heading(
        'AI Document Comparison Report',
        level=1
    )

    document.add_paragraph(report)

    temp_file = tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".docx"
    )

    document.save(temp_file.name)

    return temp_file.name


def generate_pdf(report):

    temp_file = tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".pdf"
    )

    pdf = SimpleDocTemplate(
        temp_file.name
    )

    styles = getSampleStyleSheet()

    content = []

    content.append(
        Paragraph(
            "AI Document Comparison Report",
            styles["Title"]
        )
    )

    content.append(
        Spacer(
            1,
            12
        )
    )

    paragraphs = report.split("\n")

    for para in paragraphs:

        if para.strip():

            content.append(
                Paragraph(
                    para,
                    styles["BodyText"]
                )
            )

            content.append(
                Spacer(
                    1,
                    6
                )
            )

    pdf.build(content)

    return temp_file.name