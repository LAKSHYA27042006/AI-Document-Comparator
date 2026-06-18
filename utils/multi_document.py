from itertools import combinations

from utils.pdf_extractor import (
    extract_text
)

from utils.document_analysis import (
    run_analysis
)


def compare_multiple_documents(
    documents
):

    comparisons = []

    for doc1, doc2 in combinations(
        documents,
        2
    ):

        analysis = run_analysis(
            doc1["text"],
            doc2["text"]
        )

        comparisons.append(

            {

                "doc1": doc1,

                "doc2": doc2,

                "analysis": analysis,

                "score":
                analysis["metrics"][
                    "similarity_percent"
                ]
            }
        )

    return comparisons