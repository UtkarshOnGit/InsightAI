import uuid
import os

from database.mongo import documents_collection
from utils.pdf_parser import extract_text_from_pdf
from utils.text_chunker import chunk_text

from vector_store.embedding_service import generate_embeddings
from vector_store.qdrant_service import store_embeddings


async def process_document(file_path, tenant_id):

    document_id = str(uuid.uuid4())

    # Save metadata
    documents_collection.insert_one({
        "_id": document_id,
        "tenant_id": tenant_id,
        "filename": os.path.basename(file_path)
    })

    # Extract text
    text = extract_text_from_pdf(file_path)

    # Chunk text
    chunks = chunk_text(text)

    # Generate embeddings
    embeddings = generate_embeddings(chunks)

    # Store vectors
    store_embeddings(tenant_id, document_id, chunks, embeddings)

    return document_id