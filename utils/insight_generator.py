from groq import Groq
from dotenv import load_dotenv

import os
import httpx

load_dotenv()

http_client = httpx.Client(
    verify=False
)

client = Groq(
    api_key=os.getenv("GROQ_API_KEY"),
    http_client=http_client
)


def generate_insights(results):

    similarities = []

    differences = []

    missing = []

    for item in results["similarities"][:3]:

        similarities.append(
            item["original"][:120]
        )

    for item in results["differences"][:3]:

        differences.append(
            item["original"][:120]
        )

    for item in results["missing_sections"][:3]:

        missing.append(
            item["original"][:120]
        )

    prompt = f"""
You are a senior business analyst.

Analyze the following document comparison results.

Generate:

1. Top Findings (3 bullet points)

2. Business Impact

3. Key Risks

4. Recommendation

SIMILARITIES:
{similarities}

DIFFERENCES:
{differences}

MISSING:
{missing}

Return a concise executive summary.
"""

    try:

        response = client.chat.completions.create(

            model="llama-3.1-8b-instant",

            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],

            temperature=0.2,
            max_tokens=500
        )

        return response.choices[0].message.content

    except Exception as e:

        return f"Insight generation failed: {str(e)}"