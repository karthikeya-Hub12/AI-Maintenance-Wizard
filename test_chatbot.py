from backend.rag import search_documents
from backend.chatbot import ask_llm

question = "What is the objective of this maintenance wizard?"

docs = search_documents(question)

context = "\n".join(
    [doc.page_content for doc in docs]
)

answer = ask_llm(
    context,
    question
)

print("\n")
print("=" * 50)
print("QUESTION:")
print(question)

print("\n")
print("=" * 50)
print("ANSWER:")
print(answer)