from app.services.vector_store_service import (
    add_document,
    search
)

add_document(
    "Gradient Descent là thuật toán tối ưu."
)

add_document(
    "Neural Network gồm nhiều layer."
)

add_document(
    "Transformer sử dụng Attention."
)

results = search(
    "Gradient Descent dùng để làm gì?"
)

print(results)