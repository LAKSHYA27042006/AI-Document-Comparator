from groq import Groq
from dotenv import load_dotenv
import os
import httpx

load_dotenv()

# SSL workaround for corporate networks
http_client = httpx.Client(
    verify=False
)

client = Groq(
    api_key=os.getenv("GROQ_API_KEY"),
    http_client=http_client
)


def generate_report(results):

    report = []

    report.append(
        "# AI DOCUMENT COMPARISON REPORT\n"
    )

    # =====================================
    # Similarities
    # =====================================

    report.append(
        "\n## SIMILARITIES\n"
    )

    if results["similarities"]:

        for item in results["similarities"][:10]:

            report.append(
                f"- {item['original'][:200]}"
            )

    else:

        report.append(
            "No similarities found."
        )

    # =====================================
    # Differences
    # =====================================

    report.append(
        "\n## DIFFERENCES\n"
    )

    if results["differences"]:

        for item in results["differences"][:10]:

            report.append(
                f"""
Original:
{item['original'][:150]}

Modified:
{item['matched'][:150]}
"""
            )

    else:

        report.append(
            "No significant differences found."
        )

    # =====================================
    # Missing Sections
    # =====================================

    report.append(
        "\n## MISSING SECTIONS\n"
    )

    if results["missing_sections"]:

        for item in results["missing_sections"][:10]:

            report.append(
                f"- {item['original'][:200]}"
            )

    else:

        report.append(
            "No missing sections found."
        )

    # =====================================
    # Risk Summary
    # =====================================

    report.append(
        "\n## RISK / IMPACT SUMMARY\n"
    )

    diff_count = len(
        results["differences"]
    )

    if diff_count > 10:

        risk = "HIGH"

    elif diff_count > 5:

        risk = "MEDIUM"

    else:

        risk = "LOW"

    report.append(
        f"Overall Risk Level: {risk}"
    )

    # =====================================
    # Final Change Report
    # =====================================

    report.append(
        "\n## FINAL CHANGE REPORT\n"
    )

    report.append(
        f"""
Total Similar Sections:
{len(results['similarities'])}

Total Differences:
{len(results['differences'])}

Missing Sections:
{len(results['missing_sections'])}

Overall Impact:
{risk}

Recommendation:
Review highlighted differences before approval.
"""
    )

    return "\n".join(report)