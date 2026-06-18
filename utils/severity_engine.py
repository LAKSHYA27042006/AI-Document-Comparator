def analyze_severity(results):

    high = []
    medium = []
    low = []

    # Missing sections are usually serious
    for item in results["missing_sections"]:

        text = item["original"][:150]

        high.append(text)

    # Differences are medium severity
    for item in results["differences"]:

        text = item["original"][:150]

        medium.append(text)

    # Similar sections are low severity
    for item in results["similarities"]:

        text = item["original"][:150]

        low.append(text)

    return {
        "high": high[:5],
        "medium": medium[:5],
        "low": low[:5]
    }