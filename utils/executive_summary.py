def generate_executive_summary(metrics, severity):

    critical_issues = len(severity["high"])

    similarity = metrics["similarity_percent"]

    if critical_issues > 0:

        status = "⚠ REVIEW REQUIRED"

        recommendation = (
            "Manual review recommended before approval."
        )

    elif similarity >= 80:

        status = "✅ APPROVED"

        recommendation = (
            "Documents are highly similar."
        )

    else:

        status = "🟡 REVIEW SUGGESTED"

        recommendation = (
            "Minor differences detected."
        )

    return {
        "status": status,
        "recommendation": recommendation,
        "critical_issues": critical_issues
    }