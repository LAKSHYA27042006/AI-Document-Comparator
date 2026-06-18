from utils.chunker import split_into_chunks

from utils.semantic_matcher import (
    compare_chunks
)

from utils.metrics import (
    calculate_metrics,
    calculate_risk
)

from utils.severity_engine import (
    analyze_severity
)

from utils.executive_summary import (
    generate_executive_summary
)

from utils.insight_generator import (
    generate_insights
)

from utils.report_generator import (
    generate_report
)


def run_analysis(
    text1,
    text2
):

    chunks1 = split_into_chunks(
        text1
    )

    chunks2 = split_into_chunks(
        text2
    )

    results = compare_chunks(
        chunks1,
        chunks2
    )

    metrics = calculate_metrics(
        results
    )

    risk_level = calculate_risk(
        metrics["similarity_percent"]
    )

    severity = analyze_severity(
        results
    )

    summary = generate_executive_summary(
        metrics,
        severity
    )

    insights = generate_insights(
        results
    )

    report = generate_report(
        results
    )

    return {

        "results": results,

        "metrics": metrics,

        "risk_level": risk_level,

        "severity": severity,

        "summary": summary,

        "insights": insights,

        "report": report
    }