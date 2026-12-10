
from app.ingestion.text_processor import chunk_text

sample_text = """
NexusAI is an intelligent knowledge platform.
It uses retrieval augmented generation.
It supports document ingestion and semantic search.
The platform uses Qwen as its local language model.
It can retrieve information from multiple documents.
""" * 100

chunks = chunk_text(
    sample_text,
    chunk_size=50,
    overlap=10,
)

print("Total words:", len(sample_text.split()))
print("Total chunks:", len(chunks))

for i, chunk in enumerate(chunks, start=1):
    print(f"\nChunk {i}:")
    print(chunk[:200])
