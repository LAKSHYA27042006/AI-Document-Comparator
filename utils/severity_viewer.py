import streamlit as st

def display_severity(severity):

    st.subheader("🚨 Severity Analysis")

    if severity["high"]:

        st.error(
            f"High Severity Issues: {len(severity['high'])}"
        )

        for item in severity["high"]:

            st.write("•", item)

    if severity["medium"]:

        st.warning(
            f"Medium Severity Issues: {len(severity['medium'])}"
        )

        for item in severity["medium"]:

            st.write("•", item)

    if severity["low"]:

        st.success(
            f"Low Severity Changes: {len(severity['low'])}"
        )

        for item in severity["low"][:3]:

            st.write("•", item)