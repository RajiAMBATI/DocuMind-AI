# 🧠 DocuMind AI

![Python](https://img.shields.io/badge/Python-3776AB)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B)
![Status](https://img.shields.io/badge/Status-In_Development-orange)

## Project Overview

DocuMind AI is an intelligent document analysis
platform being developed using Hybrid
Retrieval-Augmented Generation (RAG).

The project aims to simplify document analysis,
information retrieval and evidence-based
question answering.

## Current Features

- Interactive Streamlit dashboard
- PDF document uploading
- Page-wise text extraction
- Automatic document statistics
- Extracted text download
- Password-protected PDF handling
- Automated unit tests

## Technology Stack

- Python
- Streamlit
- pypdf
- Unittest
- Git and GitHub

## Current Architecture

PDF Upload
↓
Document Processing
↓
Text Extraction
↓
Document Statistics
↓
Text Download

## Installation

Clone the repository and open the project folder.

Create a virtual environment:

    python -m venv .venv

Install dependencies on Windows:

    .\.venv\Scripts\python.exe -m pip install -r requirements.txt

## Run the Application

    .\.venv\Scripts\python.exe -m streamlit run app.py

Open http://localhost:8501

## Automated Testing

    .\.venv\Scripts\python.exe -m unittest discover -s tests -v

## Development Roadmap

- [x] Project setup
- [x] Streamlit dashboard
- [x] PDF ingestion
- [x] Document statistics
- [x] Text download
- [ ] Automated testing
- [ ] Text preprocessing
- [ ] Text chunking
- [ ] Embedding generation
- [ ] Qdrant vector database
- [ ] BM25 keyword search
- [ ] Hybrid retrieval
- [ ] LLM integration
- [ ] Citation-based question answering
- [ ] Financial analytics
- [ ] RAG evaluation
- [ ] Cloud deployment

## Current Limitations

The current version supports text extraction
from PDFs containing readable text.

OCR, hybrid retrieval and AI-generated
answers are planned for future releases.

## Author

Raji Ambati

## Project Status

Under active development.

## Day 2 - Text Preprocessing and Chunking

### Implemented Features

- Unicode text normalization
- Whitespace cleaning
- Word-based tokenization
- Fixed-size text chunking
- Configurable chunk overlap
- Page-level metadata preservation
- JSON dataset generation
- Interactive chunk explorer
- Automated preprocessing tests

### Default Chunking Configuration

| Parameter     | Value     |
| ------------- | --------- |
| Chunk size    | 100 words |
| Chunk overlap | 20 words  |
| Step size     | 80 words  |
| Output format | JSON      |

### Processing Pipeline

PDF Upload -> Text Extraction -> Text Cleaning
-> Tokenization -> Chunking -> JSON Dataset

### Current Version

v0.3.0

### Limitations

Chunking is currently word-based and page-wise.
Model-specific tokenization, semantic chunking,
embeddings and vector retrieval are planned.

### Upcoming Features

- Sentence Transformer embeddings
- Cosine similarity
- Semantic search
- Qdrant vector database
