from pinecone import Pinecone, ServerlessSpec

from config import PINECONE_API_KEY, PINECONE_INDEX_NAME, JINA_EMBED_DIM

pc = Pinecone(api_key=PINECONE_API_KEY)

NAMESPACE = "tw-manual"


def get_index():
    existing = [i["name"] for i in pc.list_indexes()]
    if PINECONE_INDEX_NAME not in existing:
        pc.create_index(
            name=PINECONE_INDEX_NAME,
            dimension=JINA_EMBED_DIM,
            metric="cosine",
            spec=ServerlessSpec(cloud="aws", region="us-east-1"),
        )
    return pc.Index(PINECONE_INDEX_NAME)


def upsert_chunks(chunks, vectors, source):
    index = get_index()
    records = [
        {
            "id": f"{source}-{i}",
            "values": vectors[i],
            "metadata": {"text": chunks[i], "source": source},
        }
        for i in range(len(chunks))
    ]
    for i in range(0, len(records), 100):
        index.upsert(vectors=records[i : i + 100], namespace=NAMESPACE)


def query_top_k(vector, top_k):
    index = get_index()
    result = index.query(
        vector=vector, top_k=top_k, include_metadata=True, namespace=NAMESPACE
    )
    return [m["metadata"]["text"] for m in result["matches"]]
