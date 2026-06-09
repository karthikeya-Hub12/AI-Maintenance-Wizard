from backend.rag import search_documents

results = search_documents(
    "What is the objective of this system?"
)

for doc in results:
    print("\n")
    print(doc.page_content)
    print("=" * 50)