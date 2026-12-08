from functools import lru_cache
from sentence_transformers import SentenceTransformer

MODEL_NAME = (
    "sentence-transformers/"
    "paraphrase-multilingual-MiniLM-L12-v2"
)


@lru_cache(maxsize=1)
def get_embedding_model():
    return SentenceTransformer(MODEL_NAME, device="cpu")


def create_embeddings(texts):
    model = get_embedding_model()

    embeddings = model.encode(
        texts,
        normalize_embeddings=True
    )

    return embeddings.tolist()


if __name__ == "__main__":
    texts = [
        "Multimeter digunakan untuk mengukur tegangan.",
        "Bagaimana cara mengukur voltase?",
        "Siapa pemain sepak bola terbaik?"
    ]

    embeddings = create_embeddings(texts)

    print("Jumlah embedding:", len(embeddings))
    print("Dimensi embedding:", len(embeddings[0]))
    print("Preview vektor:", embeddings[0][:5])
