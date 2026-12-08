from rag.indexer import get_client, COLLECTION_NAME
from rag.embedder import create_embeddings


def retrieve_documents(question, top_k=3):
    client = get_client()

    collection = client.get_collection(
        name=COLLECTION_NAME,
        embedding_function=None
    )

    if collection.count() == 0:
        return []

    query_embedding = create_embeddings([question])

    results = collection.query(
        query_embeddings=query_embedding,
        n_results=min(top_k, collection.count()),
        include=[
            "documents",
            "metadatas",
            "distances"
        ]
    )

    retrieved = []

    for text, metadata, distance in zip(
        results["documents"][0],
        results["metadatas"][0],
        results["distances"][0]
    ):
        retrieved.append({
            "content": text,
            "source": metadata["source"],
            "page": metadata["page"],
            "distance": distance
        })

    return retrieved


if __name__ == "__main__":
    question = input("Pertanyaan: ")

    results = retrieve_documents(question)

    for number, result in enumerate(results, start=1):
        print(f"\nHasil {number}")
        print("Sumber:", result["source"])
        print("Distance:", round(result["distance"], 4))
        print("Konten:", result["content"])
