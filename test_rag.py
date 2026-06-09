from backend.rag import create_vector_db

db = create_vector_db(
    "data/problem_statement.pdf"
)

print("Vector Database Created Successfully")