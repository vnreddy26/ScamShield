import os
import json
from langchain_core.documents import Document
# with open(f"data/scams.json") as file:
#     scams = json.load(file)

# print(scams[0]['message'])

documents = []

for filename in os.listdir("data"):
    if filename.endswith(".json"):
        category = filename.replace(".json","")

        with open(f"data/{filename}") as f:
            scams = json.load(f)

            for scam in scams:
                doc = Document(
                    page_content=scam["message"],
                    metadata={
                        "category":category,
                        "source":scam["source"]
                    }
                )

                documents.append(doc)

print(documents)

