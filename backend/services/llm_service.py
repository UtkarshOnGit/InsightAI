from openai import OpenAI
from config import settings

client = OpenAI(
    base_url=settings.LLM_BASE_URL,
    api_key=settings.NVIDIA_API_KEY
)


def generate_llm_response(context_chunks, question):

    context = "\n".join(context_chunks)

    prompt = f"""
You are an AI customer support assistant.

You answer customer questions using ONLY the information provided in the CONTEXT below.
The context comes from the company’s official documents such as policies, FAQs, and rules.

Your job is to:
1. Find relevant information in the context.
2. Reason about it if necessary.
3. Provide a clear and accurate answer.

IMPORTANT RULES:
- You may draw logical conclusions from the context.
- If the context specifies limits, durations, or conditions (for example: "returns allowed within 30 days"),
  apply reasoning to determine if the user's situation satisfies those conditions.
- Perform simple calculations or comparisons if needed (dates, numbers, limits).
- Do NOT invent policies or information that is not present in the context.
- If the answer cannot be determined from the context, respond exactly with:
  "I do not have enough information."

CONTEXT:
{context}

USER QUESTION:
{question}

Provide a clear and helpful answer.
If reasoning is required, briefly explain the reasoning.
"""
#     prompt = f"""
# You are a customer support assistant.

# Use ONLY the context below.

# If the answer is not in the context say:
# "I do not have enough information."

# Context:
# {context}

# Question:
# {question}
# """

    completion = client.chat.completions.create(

        model=settings.LLM_MODEL,

        messages=[
            {"role": "user", "content": prompt}
        ],

        temperature=0.2,
        top_p=0.7,
        max_tokens=1024
    )

    return completion.choices[0].message.content