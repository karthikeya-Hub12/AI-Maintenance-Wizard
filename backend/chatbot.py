from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Load environment variables
load_dotenv()

# Groq LLM
llm = ChatGroq(
    model_name="llama-3.3-70b-versatile",
    temperature=0.3
)


def ask_llm(context, question):

    prompt = f"""
You are an expert maintenance engineer in a steel manufacturing plant.

Use ONLY the provided context to answer.

Context:
{context}

Question:
{question}

Provide:

1. Answer
2. Reasoning
3. Maintenance Recommendation

Keep the answer clear and professional.
"""

    response = llm.invoke(prompt)

    return response.content