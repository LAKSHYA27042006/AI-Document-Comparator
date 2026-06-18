import streamlit as st
import pandas as pd


def display_multi_results(comparisons):

    st.subheader(
        "📊 Similarity Matrix"
    )

    rows = []

    for item in comparisons:

        rows.append(
            {
                "Document A":
                item["doc1"]["name"],

                "Document B":
                item["doc2"]["name"],

                "Similarity %":
                item["score"]
            }
        )

    df = pd.DataFrame(rows)

    st.dataframe(
        df,
        use_container_width=True
    )

    pair_options = {}

    for item in comparisons:

        key = (
            f"{item['doc1']['name']} ↔ "
            f"{item['doc2']['name']}"
        )

        pair_options[key] = item

    selected_pair = st.selectbox(
        "Select Pair For Detailed Analysis",
        list(pair_options.keys())
    )

    generate = st.button(
        "🚀 Generate Detailed Report"
    )

    return (
        pair_options[selected_pair],
        generate
    )