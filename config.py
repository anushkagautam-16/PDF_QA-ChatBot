import os
from dotenv import load_dotenv

load_dotenv()

# ---- Embedding provider ----
# options: "huggingface", "openai"
EMBEDDING_PROVIDER = os.getenv("EMBEDDING_PROVIDER", "huggingface")
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "all-MiniLM-L6-v2")

# ---- LLM provider ----
# options: "anthropic", "openai"
LLM_PROVIDER = os.getenv("LLM_PROVIDER", "anthropic")
LLM_MODEL = os.getenv("LLM_MODEL", "claude-sonnet-4-6")

# ---- Chunking ----
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", 500))
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", 100))

# ---- Retrieval ----
RETRIEVAL_K = int(os.getenv("RETRIEVAL_K", 4))

# ---- LLM temperature ----
LLM_TEMPERATURE = float(os.getenv("LLM_TEMPERATURE", 0))