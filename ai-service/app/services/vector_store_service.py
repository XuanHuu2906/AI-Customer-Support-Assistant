import chromadb
import uuid
from app.services.embedding_service import generate_embedding

client = chromadb.PersistentClient(
    path="chroma_db"
)

collection = client.get_or_create_collection(
    name="documents"
)

def add_document(text: str):

    embedding = generate_embedding(text)

    collection.add(
        ids=[str(uuid.uuid4())],
        documents=[text],
        embeddings=[embedding]
    )

def search(query: str, top_k=3):

    embedding = generate_embedding(query)

    results = collection.query(
        query_embeddings=[embedding],
        n_results=top_k
    )

    return results["documents"][0]