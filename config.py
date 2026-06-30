import os
from pathlib import Path
from dotenv import load_dotenv

# Load .env from the same folder as this file (local development)
env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(dotenv_path=env_path)

# Try to read Streamlit secrets (when deployed on Streamlit Cloud)
try:
    import streamlit as st
    _secrets = st.secrets
except Exception:
    _secrets = {}


def get_setting(key, default=None):
    """Read a setting from Streamlit secrets first, then .env, then default."""
    # 1. Streamlit Cloud secrets
    try:
        if key in _secrets:
            return _secrets[key]
    except Exception:
        pass
    # 2. Environment variable (.env locally)
    return os.getenv(key, default)


# ---- Embedding provider ----
# options: "gemini", "huggingface", "openai"
EMBEDDING_PROVIDER = get_setting("EMBEDDING_PROVIDER", "gemini")
EMBEDDING_MODEL = get_setting("EMBEDDING_MODEL", "models/embedding-001")

# ---- LLM provider ----
# options: "gemini", "anthropic", "openai"
LLM_PROVIDER = get_setting("LLM_PROVIDER", "gemini")
LLM_MODEL = get_setting("LLM_MODEL", "gemini-2.5-flash-lite")

# ---- Chunking ----
CHUNK_SIZE = int(get_setting("CHUNK_SIZE", 500))
CHUNK_OVERLAP = int(get_setting("CHUNK_OVERLAP", 100))

# ---- Retrieval ----
RETRIEVAL_K = int(get_setting("RETRIEVAL_K", 4))

# ---- LLM temperature ----
LLM_TEMPERATURE = float(get_setting("LLM_TEMPERATURE", 0))


# Make the API keys available to the libraries that look for them in os.environ
# (Gemini/Anthropic/OpenAI SDKs read keys from environment variables)
for _key in ("GOOGLE_API_KEY", "ANTHROPIC_API_KEY", "OPENAI_API_KEY"):
    _val = get_setting(_key)
    if _val:
        os.environ[_key] = str(_val)
