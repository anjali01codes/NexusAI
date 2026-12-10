
from app.ingestion.pdf_loader import extract_text_from_pdf
from app.ingestion.text_processor import clean_text
from app.ingestion.langchain_chunker import chunk_text_with_langchain


# Step 1: Extract PDF text
pdf_text = extract_text_from_pdf("data/raw/sample.pdf")

# Step 2: Clean text
cleaned_text = clean_text(pdf_text)

# Step 3: Create chunks using LangChain
chunks = chunk_text_with_langchain(
    cleaned_text,
    chunk_size=500,
    chunk_overlap=50,
)

# Step 4: Display results
print("\nTotal characters:", len(cleaned_text))
print("Total chunks:", len(chunks))

for index, chunk in enumerate(chunks, start=1):
    print(f"\n========== CHUNK {index} ==========")
    print(chunk[:300])
    print("Characters in this chunk:", len(chunk))
