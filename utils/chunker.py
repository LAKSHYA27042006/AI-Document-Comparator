def split_into_chunks(text):

    paragraphs = text.split("\n")

    chunks = []

    for para in paragraphs:

        para = para.strip()

        if len(para) > 50:
            chunks.append(para)

    return chunks