
from app.ingestion.pdf_loader import extract_text_from_pdf

PDF_PATH = "data/raw/sample.pdf"

text = extract_text_from_pdf(PDF_PATH)

print("\n========== EXTRACTED PDF TEXT ==========\n")

print(text[:3000])

print("\n========== EXTRACTION SUMMARY ==========")
print("Total characters extracted:", len(text))
