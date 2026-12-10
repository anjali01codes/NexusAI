
from app.retrieval.embedding_model import EmbeddingModel


# Step 1: Load the embedding model
embedding_model = EmbeddingModel()


# Step 2: Prepare document sentences
documents = [
    "Agentic AI systems can plan tasks and use tools.",
    "AI agents can independently execute tasks.",
    "The weather is very pleasant today."
]


# Step 3: Define the user's question
query = "What can AI agents do?"


# Step 4: Generate document embeddings
document_vectors = embedding_model.embed_texts(documents)


# Step 5: Generate query embedding
query_vector = embedding_model.embed_query(query)


# Step 6: Calculate cosine similarity
similarities = []

for index, doc_vector in enumerate(document_vectors):

    # Both vectors are normalized.
    # Therefore, their dot product equals cosine similarity.
    score = sum(
        query_value * document_value
        for query_value, document_value
        in zip(query_vector, doc_vector)
    )

    similarities.append((documents[index], score))


# Step 7: Sort by similarity score
similarities.sort(
    key=lambda item: item[1],
    reverse=True
)


# Step 8: Display results
print("\nUser Question:", query)
print("\nMost Relevant Documents:")

for document, score in similarities:

    print("\nDocument:", document)
    print("Similarity Score:", round(score, 4))
