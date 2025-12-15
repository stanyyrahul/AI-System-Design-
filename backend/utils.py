
import faiss
import numpy as np

index = faiss.IndexFlatL2(384)
texts = []

def embed(text):
    return np.random.rand(384).astype('float32')

def embed_and_store(text, source):
    vec = embed(text)
    index.add(np.array([vec]))
    texts.append({"text": text, "source": source})

def search_vectors(query):
    qvec = embed(query)
    _, idx = index.search(np.array([qvec]), 1)
    return texts[idx[0][0]]["text"]
