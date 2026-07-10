import sys

from pypdf import PdfReader

from chunking import chunk_text
from embeddings import embed_texts
from vectorstore import upsert_chunks


def load_pdf_text(path):
    reader = PdfReader(path)
    return "\n".join(page.extract_text() or "" for page in reader.pages)


def ingest(path):
    print(f"Reading {path}...")
    text = load_pdf_text(path)
    chunks = chunk_text(text)
    print(f"{len(chunks)} chunks. Embedding via Jina...")

    vectors = []
    batch_size = 32
    for i in range(0, len(chunks), batch_size):
        batch = chunks[i : i + batch_size]
        vectors.extend(embed_texts(batch, task="retrieval.passage"))
        print(f"  embedded {min(i + batch_size, len(chunks))}/{len(chunks)}")

    print("Upserting to Pinecone...")
    upsert_chunks(chunks, vectors, source=path)
    print("Done.")


if __name__ == "__main__":
    pdf_path = sys.argv[1] if len(sys.argv) > 1 else "TRANSWORLD_FI_USER MANUAL_CS.pdf"
    ingest(pdf_path)
