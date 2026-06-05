import json
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS

with open("data/scams.json", "r", encoding="utf-8") as f:
    scams = json.load(f)

documents = []

# -----------------------------
# Convert into LangChain Documents
# -----------------------------

for scam in scams:

    content = f"""
Type: {scam['type']}

Message:
{scam['message']}

Indicators:
{", ".join(scam['indicators'])}

Advice:
{scam['advice']}
"""

    metadata = {
        "type": scam["type"],
        "risk_level": scam["risk_level"],
        "source": scam["source"]
    }

    documents.append(
        Document(
            page_content=content,
            metadata=metadata
        )
    )



embeddings = OpenAIEmbeddings()

vectorstore = FAISS.from_documents(documents,embeddings)

vectorstore.save_local("vectorstore")

print("✅ Scam knowledge base created!")