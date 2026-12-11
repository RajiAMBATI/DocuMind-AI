
import streamlit as st

from ingestion.pdf_reader import (
    extract_pages,
    get_statistics
)

st.set_page_config(
    page_title="DocuMind AI",
    page_icon="🧠",
    layout="wide"
)

# Sidebar
with st.sidebar:

    st.title("🧠 DocuMind AI")

    st.caption("Intelligent Document Assistant")

    st.divider()

    st.subheader("Navigation")

    st.write("🏠 Home")
    st.write("📂 Documents")
    st.write("💬 AI Chat - Coming Soon")
    st.write("📊 Analytics - Coming Soon")

    st.divider()

    st.success("System Online")

    st.caption("Version 0.2.0")


# Main dashboard
st.title("🧠 DocuMind AI")

st.subheader("Intelligent Document Analysis System")

st.write(
    "Upload and extract information from PDF documents."
)

st.divider()

# Upload document
uploaded_file = st.file_uploader(
    "Upload your PDF document",
    type=["pdf"]
)

if uploaded_file is not None:

    if uploaded_file.size > 20 * 1024 * 1024:
        st.error("Please upload a PDF below 20 MB.")
        st.stop()

    try:

        with st.spinner("Processing document..."):

            pages = extract_pages(uploaded_file)

            stats = get_statistics(pages)

        st.success("Document processed successfully!")

        st.subheader("Document Statistics")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Documents", 1)

        col2.metric("Total Pages", stats["pages"])

        col3.metric("Total Words", stats["words"])

        col4.metric(
            "Characters",
            stats["characters"]
        )

        st.divider()

        st.subheader("Document Information")

        st.write("File Name:", uploaded_file.name)

        st.write(
            f"File Size: {uploaded_file.size / 1024:.2f} KB"
        )

        if stats["words"] == 0:
            st.warning(
                "No readable text found. "
                "This PDF may require OCR."
            )

        st.divider()

        st.subheader("Extracted Content")

        for page in pages:

            with st.expander(
                f"Page {page['page']}"
            ):

                st.text(
                    page["text"]
                    or "No readable text found."
                )

        full_text = "\n\n".join(
            f"Page {page['page']}\n{page['text']}"
            for page in pages
        )

        st.download_button(
            label="Download Extracted Text",
            data=full_text.encode("utf-8"),
            file_name="extracted_document.txt",
            mime="text/plain"
        )

    except Exception as error:

        st.error(f"Error processing PDF: {error}")

else:

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Documents", 0)
    col2.metric("Total Pages", 0)
    col3.metric("Total Words", 0)
    col4.metric("Characters", 0)

    st.info("Upload a PDF document to begin.")

st.divider()

st.caption("DocuMind AI | Hybrid RAG Project")
