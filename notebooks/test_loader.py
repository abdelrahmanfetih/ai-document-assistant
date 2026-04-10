from app.ingestion.loaders import load_document

docs = load_document("data/raw/sample.pdf")

print("Number of docs:", len(docs))

print("\nFirst document example:\n")
print(docs[0])