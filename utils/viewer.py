import streamlit as st

from utils.difference_explainer import (
    explain_difference
)


def display_comparison(results):

    st.subheader(
        "🔍 Side-by-Side Comparison"
    )

    # Similar Sections

    st.markdown(
        "## ✅ Similar Sections"
    )

    for idx, item in enumerate(
        results["similarities"][:5]
    ):

        with st.expander(
            f"Similar Section {idx+1} | Score: {item['score']}%"
        ):

            col1, col2 = st.columns(2)

            with col1:

                st.markdown(
                    "### PDF A"
                )

                st.write(
                    item["original"]
                )

            with col2:

                st.markdown(
                    "### PDF B"
                )

                st.write(
                    item["matched"]
                )

    st.divider()

    # Difference Sections

    st.markdown(
        "## ⚠ Differences Found"
    )

    for idx, item in enumerate(
        results["differences"][:5]
    ):

        with st.expander(
            f"Difference {idx+1} | Score: {item['score']}%"
        ):

            col1, col2 = st.columns(2)

            with col1:

                st.markdown(
                    "### PDF A"
                )

                st.write(
                    item["original"]
                )

            with col2:

                st.markdown(
                    "### PDF B"
                )

                st.write(
                    item["matched"]
                )

            st.divider()

            st.markdown(
                "### 🤖 AI Difference Explanation"
            )

            explanation = explain_difference(
                item["original"],
                item["matched"]
            )

            st.info(
                explanation
            )