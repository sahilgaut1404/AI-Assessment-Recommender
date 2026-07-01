from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings


embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

db = Chroma(
    persist_directory="ChromaDB",
    embedding_function=embeddings
)


def retrieve_assessments(query: str, k: int = 5):
    """
    Retrieve top-k relevant SHL assessments.
    """

    docs = db.similarity_search(query, k=k)

    results = []

    for doc in docs:
        results.append({
            "name": doc.metadata.get("name"),
            "url": doc.metadata.get("url"),
            "content": doc.page_content
        })

    return results

results = retrieve_assessments(
    "Hiring Java developer"
)