from app.services.vector_store_service import search
from app.services.llm_service import generate_response


def ask(question: str) -> str:
    documents = search(question)

    context = "\n\n".join(documents)

    prompt = f"""
Dựa vào tài liệu sau để trả lời.

===== TÀI LIỆU =====
{context}

===== CÂU HỎI =====
{question}
"""

    return generate_response(prompt)