
from app.retrieval.embedding_model import EmbeddingModel


# Step 1: Load embedding model
embedding_model = EmbeddingModel()


# Step 2: Prepare sample sentences
sentences = [
    "Agentic AI systems can plan tasks and use tools.",
    "AI agents can independently execute tasks.",
    "The weather is very pleasant today."
]


# Step 3: Generate embeddings
vectors = embedding_model.embed_texts(sentences)


# Step 4: Display results
print("\nNumber of sentences:", len(sentences))
print("Number of embeddings:", len(vectors))

for index, vector in enumerate(vectors, start=1):

    print(f"\nSentence {index}: {sentences[index - 1]}")
    print("Vector dimensions:", len(vector))
    print("First 5 values:", vector[:5])
