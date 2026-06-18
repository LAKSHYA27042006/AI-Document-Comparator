def calculate_metrics(results):

    similar_count = len(results["similarities"])
    diff_count = len(results["differences"])
    missing_count = len(results["missing_sections"])
    new_count = len(results["new_sections"])

    total = (
        similar_count +
        diff_count +
        missing_count
    )

    if total == 0:
        similarity_percent = 0

    else:
        similarity_percent = round(
            (similar_count / total) * 100,
            2
        )

    return {
        "similarity_percent": similarity_percent,
        "similar_count": similar_count,
        "diff_count": diff_count,
        "missing_count": missing_count,
        "new_count": new_count
    }


def calculate_risk(similarity_percent):

    if similarity_percent >= 80:
        return "LOW"

    elif similarity_percent >= 50:
        return "MEDIUM"

    else:
        return "HIGH"