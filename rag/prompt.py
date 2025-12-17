def build_prompt(context_chunks, question):
    context_text = "\n\n".join(
        [f"- {c['content']}" for c in context_chunks]
    )

    prompt = f"""
You are an analyst assistant answering questions ONLY using the provided context.

Context:
{context_text}

Question:
{question}

Instructions:
- Answer clearly and concisely
- Do not hallucinate
- If the answer is not in the context, say so
- Mention sources in brackets (e.g., [table_page_4_0.csv] or [pdf])

Answer:
"""
    return prompt
