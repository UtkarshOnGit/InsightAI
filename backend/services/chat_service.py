from services.usage_services import log_usage
from vector_store.query_embedding import generate_query_embedding
from vector_store.qdrant_service import search_similar_chunks

from services.llm_service import generate_llm_response
from services.message_service import store_message, get_conversation_history
from services.billing_service import log_token_usage

from utils.token_counter import count_tokens


async def process_chat(
    session_id,
    tenant_id,
    user_id,
    question
):

    # Generate embedding for query
    query_embedding = generate_query_embedding(question)

    # Retrieve relevant chunks from vector DB
    chunks = search_similar_chunks(query_embedding, tenant_id)

    # Remove duplicates and limit context
    chunks = list(dict.fromkeys(chunks))[:5]

    print("\nRetrieved chunks:")
    for c in chunks:
        print(c[:200])

    # Load previous conversation
    history = await get_conversation_history(session_id)

    history_text = "\n".join(
        [f"{m['role']}: {m['content']}" for m in history]
    )

    full_question = f"""
Conversation history:
{history_text}

User question:
{question}
"""

    # Generate answer from LLM
    answer = generate_llm_response(chunks, full_question)

    # Token calculation
    input_tokens = count_tokens(question)
    output_tokens = count_tokens(answer)
    total_tokens = input_tokens + output_tokens

    # Store user message
    await store_message(
        session_id,
        tenant_id,
        user_id,
        "user",
        question,
        input_tokens
    )

    # Store assistant message
    await store_message(
        session_id,
        tenant_id,
        user_id,
        "assistant",
        answer,
        output_tokens
    )

    # Log detailed usage
    await log_usage(
        tenant_id,
        session_id,
        user_id,
        input_tokens,
        output_tokens
    )

    # Track billing usage
    await log_token_usage(
        tenant_id,
        total_tokens
    )

    return answer