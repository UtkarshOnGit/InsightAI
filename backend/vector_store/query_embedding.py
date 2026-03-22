from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")


def generate_query_embedding(query: str):

    embedding = model.encode(query)

    return embedding.tolist()