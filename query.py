import sys

from google import genai

from config import GEMINI_API_KEY, GEMINI_MODEL, TOP_K
from embeddings import embed_query
from vectorstore import query_top_k

client = genai.Client(api_key=GEMINI_API_KEY)

PROMPT_TEMPLATE = """Answer the question using ONLY the context below. If the context doesn't contain the answer, say so.

Context:
{context}

Question: {question}

Answer:"""


def ask(question, top_k=TOP_K):
    qvec = embed_query(question)
    chunks = query_top_k(qvec, top_k)
    context = "\n\n---\n\n".join(chunks)
    prompt = PROMPT_TEMPLATE.format(context=context, question=question)

    response = client.models.generate_content(model=GEMINI_MODEL, contents=prompt)
    return response.text


if __name__ == "__main__":
    q = " ".join(sys.argv[1:]) or input("Question: ")
    print(ask(q))
