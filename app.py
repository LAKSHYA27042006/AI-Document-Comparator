import streamlit as st

from utils.pdf_extractor import extract_text
from utils.chunker import split_into_chunks
from utils.semantic_matcher import compare_chunks
from utils.report_generator import generate_report

from utils.metrics import (
    calculate_metrics,
    calculate_risk
)

from utils.viewer import (
    display_comparison
)

from utils.severity_engine import (
    analyze_severity
)

from utils.severity_viewer import (
    display_severity
)

from utils.executive_summary import (
    generate_executive_summary
)

from utils.report_exporter import (
    generate_docx,
    generate_pdf
)

from utils.insight_generator import (
    generate_insights
)

st.set_page_config(
    page_title="Enterprise AI Document Analyzer",
    layout="wide"
)

st.title("🧠 Enterprise AI Document Analyzer")

st.caption("Semantic Comparison | NLP Analysis | AI Reporting")

st.markdown(
    """
**Upload Documents** ➜ **Choose Pair** ➜ **Generate Detailed Report**
"""
)

st.info(
    "Upload two PDFs, choose the pair to compare, and generate a detailed enterprise report with executive-level insights."
)

st.markdown(
    """
### Analysis workflow
- Executive Summary
- Smart Executive Insights
- Key Metrics
- Side By Side Comparison
- Severity Analysis
- Comparison Summary
- Similarities
- Differences
- Missing Sections
- Risk / Impact Summary
- Final Change Report
- Download TXT / DOCX / PDF
"""
)


def save_uploaded_file(uploaded_file):
    path = f"uploads/{uploaded_file.name}"

    with open(path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    return path


def load_text_from_upload(uploaded_file):
    path = save_uploaded_file(uploaded_file)
    return extract_text(path)


def run_document_analysis(document_a, document_b):
    st.subheader("📂 Selected Documents")
    col1, col2 = st.columns(2)

    with col1:
        st.info(f"Document A: {document_a['name']}")

    with col2:
        st.info(f"Document B: {document_b['name']}")

    with st.spinner("Chunking documents..."):
        chunks1 = split_into_chunks(document_a["text"])
        chunks2 = split_into_chunks(document_b["text"])

    with st.spinner("Performing semantic comparison..."):
        results = compare_chunks(chunks1, chunks2)

    metrics = calculate_metrics(results)
    risk_level = calculate_risk(metrics["similarity_percent"])
    severity = analyze_severity(results)
    summary = generate_executive_summary(metrics, severity)

    with st.spinner("Generating executive insights..."):
        insights = generate_insights(results)

    if summary["critical_issues"] > 0:
        st.error(f"⚠ {summary['status']}")
    elif metrics["similarity_percent"] >= 80:
        st.success(f"✅ {summary['status']}")
    else:
        st.warning(f"🟡 {summary['status']}")

    st.divider()

    st.subheader("📋 Executive Summary")
    col1, col2 = st.columns(2)

    with col1:
        st.markdown(
            f"""
**Overall Similarity:** {metrics['similarity_percent']}%

**Critical Issues:** {summary['critical_issues']}

**Status:** {summary['status']}
"""
        )

    with col2:
        st.success(
            f"""
**Recommendation:**

{summary['recommendation']}
"""
        )

    st.divider()

    st.subheader("🧠 Smart Executive Insights")
    st.info(insights)
    st.divider()

    st.subheader("📈 Key Metrics")
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(label="Similarity", value=f"{metrics['similarity_percent']}%")

    with col2:
        st.metric(label="Risk Level", value=risk_level)

    with col3:
        st.metric(label="Critical Issues", value=summary["critical_issues"])

    with col4:
        st.metric(label="New Sections", value=metrics["new_count"])

    st.progress(metrics["similarity_percent"] / 100)
    st.divider()

    st.subheader("📑 Comparison Summary")
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Similarities", len(results["similarities"]))

    with col2:
        st.metric("Differences", len(results["differences"]))

    with col3:
        st.metric("Missing Sections", len(results["missing_sections"]))

    st.divider()

    with st.expander("✅ Similarities", expanded=False):
        if results["similarities"]:
            for idx, item in enumerate(results["similarities"][:10]):
                st.markdown(f"**{idx + 1}. Score: {item['score']}%**")
                st.write(item["original"])
                st.write(item["matched"])
                st.markdown("---")
        else:
            st.write("No similar sections detected.")

    with st.expander("⚠ Differences", expanded=False):
        if results["differences"]:
            for idx, item in enumerate(results["differences"][:10]):
                st.markdown(f"**{idx + 1}. Score: {item['score']}%**")
                st.write(item["original"])
                st.write(item["matched"])
                st.markdown("---")
        else:
            st.write("No significant differences found.")

    with st.expander("🚧 Missing Sections", expanded=False):
        if results["missing_sections"]:
            for idx, item in enumerate(results["missing_sections"][:10]):
                st.markdown(f"**{idx + 1}.**")
                st.write(item["original"])
                st.markdown("---")
        else:
            st.write("No missing sections detected.")

    st.divider()

    with st.expander("📊 Risk / Impact Summary", expanded=False):
        st.markdown(
            f"""
**Risk Level:** {risk_level}

**Similarity Score:** {metrics['similarity_percent']}%

**Critical Issues:** {summary['critical_issues']}

**Impact:** {summary['recommendation']}
"""
        )

    st.divider()

    with st.expander("🔍 Side-by-Side Comparison", expanded=False):
        display_comparison(results)

    st.divider()

    with st.expander("🚨 Severity Analysis", expanded=False):
        display_severity(severity)

    st.divider()

    report = generate_report(results)

    with st.expander("🧾 Final Change Report", expanded=True):
        st.text_area("Generated Report", report, height=700)

    st.divider()

    docx_file = generate_docx(report)
    pdf_file = generate_pdf(report)

    st.subheader("📥 Download Reports")
    st.download_button(
        label="⬇ Download TXT Report",
        data=report,
        file_name=f"{document_a['name']}_vs_{document_b['name']}.txt",
        mime="text/plain"
    )

    with open(docx_file, "rb") as file:
        st.download_button(
            label="⬇ Download DOCX Report",
            data=file.read(),
            file_name=f"{document_a['name']}_vs_{document_b['name']}.docx",
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        )

    with open(pdf_file, "rb") as file:
        st.download_button(
            label="⬇ Download PDF Report",
            data=file.read(),
            file_name=f"{document_a['name']}_vs_{document_b['name']}.pdf",
            mime="application/pdf"
        )

    return report

# ==========================================
# Initialize Variables
# ==========================================

pdf1 = None
pdf2 = None
uploaded_files = None
selected_doc_a = None
selected_doc_b = None
submit = False

mode = st.radio(
    "Select Comparison Mode",
    [
        "Two Document Comparison",
        "Multi Document Comparison"
    ],
    horizontal=True
)

if mode == "Two Document Comparison":
    st.subheader("📤 Upload Documents")

    pdf1 = st.file_uploader(
        "Upload First PDF",
        type=["pdf"],
        key="pdf1"
    )

    pdf2 = st.file_uploader(
        "Upload Second PDF",
        type=["pdf"],
        key="pdf2"
    )

    submit = st.button("🚀 Generate Detailed Report")

else:
    st.subheader("📤 Upload Documents")

    uploaded_files = st.file_uploader(
        "Upload multiple PDFs to compare",
        type=["pdf"],
        accept_multiple_files=True,
        key="multi_pdf"
    )

    if uploaded_files:
        if len(uploaded_files) < 2:
            st.warning("Please upload at least 2 PDFs to choose a pair.")
        else:
            names = [file.name for file in uploaded_files]
            col1, col2 = st.columns(2)

            with col1:
                selected_doc_a = st.selectbox(
                    "Choose Document A",
                    names,
                    key="select_doc_a"
                )

            with col2:
                selected_doc_b = st.selectbox(
                    "Choose Document B",
                    [name for name in names if name != selected_doc_a],
                    key="select_doc_b"
                )

            submit = st.button("🚀 Generate Detailed Report")
if (
    mode == "Two Document Comparison"
    and pdf1
    and pdf2
    and submit
):
    document_a = {
        "name": pdf1.name,
        "text": load_text_from_upload(pdf1)
    }

    document_b = {
        "name": pdf2.name,
        "text": load_text_from_upload(pdf2)
    }

    run_document_analysis(document_a, document_b)

elif (
    mode == "Multi Document Comparison"
    and uploaded_files
    and len(uploaded_files) >= 2
    and selected_doc_a
    and selected_doc_b
    and submit
):
    document_a_file = next(
        file for file in uploaded_files if file.name == selected_doc_a
    )

    document_b_file = next(
        file for file in uploaded_files if file.name == selected_doc_b
    )

    document_a = {
        "name": document_a_file.name,
        "text": load_text_from_upload(document_a_file)
    }

    document_b = {
        "name": document_b_file.name,
        "text": load_text_from_upload(document_b_file)
    }

    run_document_analysis(document_a, document_b)