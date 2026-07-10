import requests

from config import JINA_API_KEY, JINA_EMBED_MODEL, JINA_EMBED_DIM

JINA_URL = "https://api.jina.ai/v1/embeddings"


def embed_texts(texts, task="retrieval.passage"):
    """Embed a list of texts via Jina AI cloud API. Returns list of float vectors."""
    resp = requests.post(
        JINA_URL,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {JINA_API_KEY}",
        },
        json={
            "model": JINA_EMBED_MODEL,
            "task": task,
            "dimensions": JINA_EMBED_DIM,
            "input": texts,
        },
        timeout=60,
    )
    resp.raise_for_status()
    data = resp.json()["data"]
    data.sort(key=lambda d: d["index"])
    return [d["embedding"] for d in data]


def embed_query(text):
    return embed_texts([text], task="retrieval.query")[0]
