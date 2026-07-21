from app.services.document_service import load_pdf
from app.utils.text_splitter import split_text

text = load_pdf("documents/machine_learning_sample.pdf")

chunks = split_text(text)

print(f"So chunk: {len(chunks)}")

for i, chunk in enumerate(chunks):
    print("=" * 50)
    print(f"Chunk {i+1}")
    print(chunk)