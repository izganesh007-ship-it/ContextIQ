import os


class Config:
    """Centralized configuration loaded from environment variables."""

    def __init__(self):
        # LLM Provider: 'ollama' or 'openai'
        self.LLM_PROVIDER = os.getenv("LLM_PROVIDER", "ollama").lower()

        # Ollama settings
        self.OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
        self.OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama2")

        # OpenAI-compatible settings
        self.OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
        self.OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")
        self.OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-3.5-turbo")

        # RAG / Chunking settings
        self.CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", "500"))
        self.CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", "50"))

        # App settings
        self.MAX_CHAT_HISTORY = int(os.getenv("MAX_CHAT_HISTORY", "100"))