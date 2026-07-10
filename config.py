import os
from dotenv import load_dotenv

load_dotenv()

JINA_API_KEY = os.environ["JINA_API_KEY"]
PINECONE_API_KEY = os.environ["PINECONE_API_KEY"]
GEMINI_API_KEY = os.environ["GEMINI_API_KEY"]
PINECONE_INDEX_NAME = os.environ.get("PINECONE_INDEX_NAME", "pdf-index")

JINA_EMBED_MODEL = "jina-embeddings-v3"
JINA_EMBED_DIM = 768
GEMINI_MODEL = "gemini-3-flash-preview"

CHUNK_SIZE = 1000
CHUNK_OVERLAP = 150
TOP_K = 5
