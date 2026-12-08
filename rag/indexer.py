from pathlib import Path
import chromadb

from rag.loader import load_documents
from rag.chunker import chunk_documents
from rag.embedder import create_embeddings

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "rag" / "embeddings"

COLLECTION_NAME = "labmate_documents"


def get_client():
    return chromadb.PersistentClient(
        path=str(DB_PATH)
    )


def build_index():
    documents = load_documents()
    chunks = chunk_documents(documents)

    if not chunks:
        raise ValueError("Tidak ada dokumen untuk diindeks.")

    texts = [chunk["content"] for chunk in chunks]

    print("Membuat embeddings...")
    embeddings = create_embeddings(texts)

    client = get_client()

    collection = client.get_or_create_collection(
        name=COLLECTION_NAME,
        embedding_function=None,
        metadata={"hnsw:space": "cosine"}
    )

    # Hapus data index lama agar tidak ada data usang
    old_ids = collection.get()["ids"]

    if old_ids:
        collection.delete(ids=old_ids)

    collection.upsert(
        ids=[chunk["id"] for chunk in chunks],
        documents=texts,
        embeddings=embeddings,
        metadatas=[
            {
                "source": chunk["source"],
                "page": chunk["page"] or 0
            }
            for chunk in chunks
        ]
    )

    print("Index berhasil dibuat.")
    print("Total dokumen:", len(documents))
    print("Total chunks:", collection.count())


if __name__ == "__main__":
    build_index()
