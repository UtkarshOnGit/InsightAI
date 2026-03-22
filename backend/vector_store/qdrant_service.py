from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams, Distance, PointStruct, Filter, FieldCondition, MatchValue
import uuid


qdrant_client = QdrantClient("localhost", port=6333)

VECTOR_COLLECTION = "document_embeddings"

VECTOR_SIZE = 384


def create_collection_if_not_exists():

    collections = qdrant_client.get_collections().collections

    collection_names = [c.name for c in collections]

    if VECTOR_COLLECTION not in collection_names:

        print("Creating Qdrant collection...")

        qdrant_client.create_collection(
            collection_name=VECTOR_COLLECTION,
            vectors_config=VectorParams(
                size=VECTOR_SIZE,
                distance=Distance.COSINE
            )
        )


def store_embeddings(tenant_id, document_id, chunks, embeddings):

    create_collection_if_not_exists()

    points = []

    for chunk, embedding in zip(chunks, embeddings):

        points.append(
            PointStruct(
                id=str(uuid.uuid4()),
                vector=embedding,
                payload={
                    "tenant_id": tenant_id,
                    "document_id": document_id,
                    "text": chunk
                }
            )
        )

    qdrant_client.upsert(
        collection_name=VECTOR_COLLECTION,
        points=points
    )


def search_similar_chunks(query_embedding, tenant_id):

    tenant_id = str(tenant_id).strip()

    results = qdrant_client.search(
        collection_name=VECTOR_COLLECTION,
        query_vector=query_embedding,
        limit=20,
        query_filter=Filter(
            must=[
                FieldCondition(
                    key="tenant_id",
                    match=MatchValue(value=tenant_id)
                )
            ]
        )
    )

    chunks = []

    for r in results:
        chunks.append(r.payload["text"])

    return chunks