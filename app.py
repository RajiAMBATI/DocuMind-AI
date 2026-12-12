
import json
from io import BytesIO

import streamlit as st

from ingestion.pdf_reader import (
    extract_pages,
    get_statistics
)

from ingestion.text_processing import (
    clean_text,
    build_chunks
)


# Page configuration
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

    st.subheader("Development Status")

    st.success("Day 1: PDF Extraction")

    st.success("Day 2: Text Processing")

    st.info("Day 3: Embeddings - Coming Soon")

    st.divider()

    st.subheader("Chunking Settings")

    chunk_size = st.slider(
        "Chunk Size (words)",
        min_value=50,
        max_value=200,
        value=100,
        step=25
    )

    overlap = st.slider(
        "Chunk Overlap (words)",
        min_value=0,
        max_value=40,
        value=20,
        step=5
    )

    st.caption(
        f"Step size: {chunk_size - overlap} words"
    )

    st.divider()

    st.caption("Version 0.3.0")


# Main dashboard
st.title("🧠 DocuMind AI")

st.subheader(
    "Intelligent Document Processing System"
)

st.write(
    "Upload, extract, clean and divide "
    "documents into AI-ready text chunks."
)

st.divider()


# Upload PDF
uploaded_file = st.file_uploader(
    "Upload your PDF document",
    type=["pdf"]
)


if uploaded_file is not None:

    if uploaded_file.size > 20 * 1024 * 1024:

        st.error(
            "Please upload a PDF below 20 MB."
        )

        st.stop()

    try:

        with st.spinner("Processing document..."):

            pdf_file = BytesIO(
                uploaded_file.getvalue()
            )

            # Day 1: Extract PDF pages
            pages = extract_pages(pdf_file)

            stats = get_statistics(pages)

            # Day 2: Create text chunks
            chunks = build_chunks(
                pages,
                uploaded_file.name,
                chunk_size,
                overlap
            )

            total_chunks = len(chunks)

            average_words = (
                sum(
                    chunk["word_count"]
                    for chunk in chunks
                ) / total_chunks
                if total_chunks > 0 else 0
            )

        st.success(
            "Document processed successfully!"
        )

        # Dashboard statistics
        st.subheader("Document Analytics")

        col1, col2, col3, col4, col5 = (
            st.columns(5)
        )

        col1.metric("Documents", 1)

        col2.metric(
            "Pages", stats["pages"]
        )

        col3.metric(
            "Words", stats["words"]
        )

        col4.metric(
            "Characters", stats["characters"]
        )

        col5.metric(
            "Chunks", total_chunks
        )

        st.caption(
            f"Average chunk length: "
            f"{average_words:.1f} words"
        )

        st.divider()

        st.write(
            "File Name:", uploaded_file.name
        )

        st.write(
            f"File Size: "
            f"{uploaded_file.size / 1024:.2f} KB"
        )

        if not chunks:

            st.warning(
                "No readable text found. "
                "This PDF may require OCR."
            )

        # Create dashboard tabs
        tab1, tab2, tab3, tab4 = st.tabs([
            "Original Text",
            "Cleaned Text",
            "Text Chunks",
            "JSON Data"
        ])

        # TAB 1: Original extracted text
        with tab1:

            st.subheader("Extracted PDF Content")

            for page in pages:

                with st.expander(
                    f"Page {page['page']}"
                ):

                    st.text(
                        page["text"]
                        or "No readable text."
                    )

            full_text = "\n\n".join(
                f"Page {page['page']}\n"
                f"{page['text']}"
                for page in pages
            )

            st.download_button(
                label="Download Extracted Text",
                data=full_text.encode("utf-8"),
                file_name="extracted_document.txt",
                mime="text/plain"
            )

        # TAB 2: Cleaned text
        with tab2:

            st.subheader("Preprocessed Text")

            for page in pages:

                with st.expander(
                    f"Page {page['page']}"
                ):

                    st.text(
                        clean_text(page["text"])
                        or "No readable text."
                    )

        # TAB 3: Text chunks
        with tab3:

            st.subheader("Chunk Explorer")

            st.write(
                "Total chunks:", total_chunks
            )

            st.write(
                "Chunk size:", chunk_size,
                "words"
            )

            st.write(
                "Overlap:", overlap,
                "words"
            )

            if chunks:

                selected = st.selectbox(
                    "Select a chunk",
                    range(total_chunks),
                    format_func=lambda i: (
                        f"Chunk {i + 1} | "
                        f"Page {chunks[i]['page']}"
                    )
                )

                current_chunk = chunks[selected]

                st.write(
                    "Chunk ID:",
                    current_chunk["chunk_id"]
                )

                st.write(
                    "Source:",
                    current_chunk["source_file"]
                )

                st.write(
                    "Page:",
                    current_chunk["page"]
                )

                st.write(
                    "Word Count:",
                    current_chunk["word_count"]
                )

                st.divider()

                st.text(current_chunk["text"])

            else:

                st.info("No chunks available.")

        # TAB 4: JSON dataset
        with tab4:

            st.subheader("Structured JSON Dataset")

            st.caption(
                "Preview of the first five chunks"
            )

            st.json(chunks[:5])

            json_data = json.dumps(
                chunks,
                indent=4,
                ensure_ascii=False
            )

            st.download_button(
                label="Download Complete JSON Dataset",
                data=json_data.encode("utf-8"),
                file_name="document_chunks.json",
                mime="application/json"
            )

    except Exception as error:

        st.error(
            f"Error processing document: {error}"
        )


else:

    col1, col2, col3, col4, col5 = (
        st.columns(5)
    )

    col1.metric("Documents", 0)

    col2.metric("Pages", 0)

    col3.metric("Words", 0)

    col4.metric("Characters", 0)

    col5.metric("Chunks", 0)

    st.info(
        "Upload a PDF document to get started."
    )


st.divider()

st.caption(
    "DocuMind AI | Day 2 | "
    "Text Preprocessing and Chunking"
)
