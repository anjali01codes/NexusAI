
from sentence_transformers import SentenceTransformer


class EmbeddingModel:

    def __init__(
        self,
        model_name="sentence-transformers/all-MiniLM-L6-v2",
        device="cpu"
    ):
        print("Loading embedding model...")

        self.model = SentenceTransformer(
            model_name,
            device=device
        )

        print("Embedding model loaded successfully!")

    def embed_texts(self, texts: list[str]) -> list[list[float]]:

        embeddings = self.model.encode(
            texts,
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        return embeddings.tolist()

    def embed_query(self, query: str) -> list[float]:

        embedding = self.model.encode(
            query,
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        return embedding.tolist()
