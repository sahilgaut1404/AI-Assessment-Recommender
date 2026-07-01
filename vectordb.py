import json
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings

with open("catalog.json","r",encoding="utf-8") as f:
    catalog=json.load(f)
documents=[]

for item in catalog:

    text = f"""
Assessment Name:
{item.get("name","")}

Description:
{item.get("description","")}

Skills:
{', '.join(item.get("keys", []))}

Languages:
{', '.join(item.get("languages", []))}

Job Levels:
{', '.join(item.get("job_levels", []))}

Duration:
{item.get("duration","")}

Remote:
{item.get("remote","")}

Adaptive:
{item.get("adaptive","")}

URL:
{item.get("link","")}
"""

    doc = Document(
        page_content=text,
    metadata={
    "name": item.get("name", ""),
    "url": item.get("link", ""),
    "duration": str(item.get("duration", "")),
    "remote": str(item.get("remote", "")),
    "adaptive": str(item.get("adaptive", "")),
    "languages": ", ".join(item.get("languages", [])),
    "job_levels": ", ".join(item.get("job_levels", [])),
    "skills": ", ".join(item.get("keys", []))
}
    )
    documents.append(doc)
print(f"Documents created: {len(documents)}")

#Creating Embeddings

embeddings=HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

db=Chroma.from_documents(documents,embeddings,persist_directory="ChromaDB")
print("Created Successfully")