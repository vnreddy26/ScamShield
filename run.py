from rag_engine import analyze_scam

print("🛡️ ScamShield AI Started")
print("Type 'exit' to quit\n")

while True:

    query = input("Enter message: ")

    if query.lower() == "exit":
        break

    result = analyze_scam(query)

    print("\n========================")
    print("AI ANALYSIS:\n")
    print(result["response"])
    print("\nRETRIEVED SCAM KNOWLEDGE:\n")
    print(result["retrieved_docs"])
    
    print("========================\n")
