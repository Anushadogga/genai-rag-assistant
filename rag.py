import json
import numpy as np
from embeddings import get_embedding

with open("docs.json") as f:
    documents = json.load(f)

vector_store = []

def cosine_similarity(a, b):

    a = np.array(a)
    b = np.array(b)

    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


def build_vector_store():

    global vector_store

    for doc in documents:

        embedding = get_embedding(doc["content"])

        vector_store.append({
            "content": doc["content"],
            "embedding": embedding
        })


def retrieve_chunks(query, top_k=3):

    query_embedding = get_embedding(query)

    scores = []

    for item in vector_store:

        score = cosine_similarity(query_embedding, item["embedding"])

        scores.append((score, item["content"]))

    scores.sort(reverse=True)

    results = scores[:top_k]

    return [r[1] for r in results], [r[0] for r in results]