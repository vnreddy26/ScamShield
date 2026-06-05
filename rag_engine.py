from langchain_openai import ChatOpenAI
from langchain_openai import OpenAIEmbeddings

from langchain_community.vectorstores import FAISS

embeddings = OpenAIEmbeddings()

vectorstore = FAISS.load_local("vectorstore",embeddings,allow_dangerous_deserialization=True)

retriever = vectorstore.as_retriever(search_kwargs={"k":3})

llm = ChatOpenAI(model="gpt-4.1-mini",temperature=0)

def analyze_scam(user_query: str):

    # 1. Retrieve similar scam patterns
    docs = retriever.invoke(user_query)

    # 2. Build context
    context = ""

    for doc in docs:
        context += f"""
        Type: {doc.metadata.get('type')}
        Risk Level: {doc.metadata.get('risk_level')}
        Source: {doc.metadata.get('source')}
{doc.page_content}

--------------------------------
"""

    # 3. Prompt
    prompt = f"""
You are an expert cybersecurity scam detection assistant.

Use ONLY the retrieved scam knowledge below to analyze the message.

Retrieved Scam Knowledge:
{context}

User Message:
{user_query}

Return your answer in this format:

Scam Probability: %
Scam Type:
Reasoning:
Risk Indicators:
Recommended Action:
"""

    # 4. Generate response
    response = llm.invoke(prompt)

    return {
        "response": response.content,
        "retrieved_docs": context
    }