from utils.similarity_engine import calculate_similarity


def compare_chunks(chunks1, chunks2):

    similarities = []
    differences = []
    missing_sections = []
    matched_chunks = set()

    for chunk1 in chunks1:

        best_score = 0
        best_match = ""

        for chunk2 in chunks2:

            score = calculate_similarity(
                chunk1,
                chunk2
            )

            if score > best_score:

                best_score = score
                best_match = chunk2

        result = {
            "original": chunk1,
            "matched": best_match,
            "score": round(best_score * 100, 2)
        }

        if best_score >= 0.80:

            similarities.append(result)
            matched_chunks.add(best_match)

        elif best_score >= 0.50:

            differences.append(result)
            matched_chunks.add(best_match)

        else:

            missing_sections.append(result)

    new_sections = []

    for chunk in chunks2:

        if chunk not in matched_chunks:

            new_sections.append({
                "text": chunk
            })

    return {
        "similarities": similarities,
        "differences": differences,
        "missing_sections": missing_sections,
        "new_sections": new_sections
    }