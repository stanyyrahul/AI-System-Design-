
from utils import search_vectors

def answer_query(query):
    context = search_vectors(query)
    return f"Answer based on context: {context}"
