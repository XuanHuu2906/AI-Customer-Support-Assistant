from app.services.embedding_service import generate_embedding

text = "Gradient Descent là thuật toán tối ưu."

embedding = generate_embedding(text)

print(type(embedding))
print(len(embedding))
print(embedding[:10])  # In 10 giá trị đầu tiên