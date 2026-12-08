from rag.loader import load_documents


def chunk_documents(documents, chunk_size=500, overlap=100):
    if chunk_size <= 0 or not 0 <= overlap < chunk_size:
        raise ValueError("Konfigurasi chunk tidak valid.")

    chunks = []

    for document in documents:
        text = document["content"].strip()
        start = 0
        chunk_number = 1

        while start < len(text):
            end = min(start + chunk_size, len(text))

            chunk_text = text[start:end]

            chunks.append({
                "id": (
                    f"{document['source']}_"
                    f"{document['page'] or 0}_"
                    f"{chunk_number}"
                ),
                "source": document["source"],
                "page": document["page"],
                "content": chunk_text
            })

            if end == len(text):
                break

            start = end - overlap
            chunk_number += 1

    return chunks


if __name__ == "__main__":
    documents = load_documents()
    chunks = chunk_documents(documents)

    print(f"Total dokumen: {len(documents)}")
    print(f"Total chunks: {len(chunks)}")

    for chunk in chunks:
        print("\nID:", chunk["id"])
        print("Karakter:", len(chunk["content"]))
        print("Preview:", chunk["content"][:80])
