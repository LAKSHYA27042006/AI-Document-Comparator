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


def explain_difference(
    original,
    matched
):

    prompt = f"""
You are an expert business analyst.

Compare these two document sections.

ORIGINAL SECTION:
{original}

MODIFIED SECTION:
{matched}

Generate:

1. Difference Summary

2. Business Impact

3. Severity
(Low / Medium / High)

4. Recommendation

Keep the response concise.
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
            max_tokens=300
        )

        return response.choices[0].message.content

    except Exception as e:

        return (
            f"Explanation failed: {str(e)}"
        )