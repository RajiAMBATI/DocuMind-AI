
import unicodedata


# Function 1: Clean extracted text
def clean_text(text):

    text = unicodedata.normalize("NFC", text)

    return " ".join(text.split())


# Function 2: Split text into words
def tokenize(text):

    return clean_text(text).split()


# Function 3: Create overlapping chunks
def chunk_text(text, chunk_size=100, overlap=20):

    if chunk_size <= 0 or not 0 <= overlap < chunk_size:
        raise ValueError(
            "Require chunk_size > 0 and "
            "0 <= overlap < chunk_size."
        )

    words = tokenize(text)

    chunks = []

    step = chunk_size - overlap

    for start in range(0, len(words), step):

        end = start + chunk_size

        chunks.append(
            " ".join(words[start:end])
        )

        if end >= len(words):
            break

    return chunks


# Function 4: Create chunks with metadata
def build_chunks(
    pages,
    filename,
    chunk_size=100,
    overlap=20
):

    records = []

    for page in pages:

        texts = chunk_text(
            page["text"],
            chunk_size,
            overlap
        )

        for index, text in enumerate(
            texts, start=1
        ):

            records.append({
                "chunk_id":
                    f"p{page['page']:04d}-c{index:04d}",

                "source_file": filename,

                "page": page["page"],

                "word_count": len(text.split()),

                "text": text
            })

    return records
