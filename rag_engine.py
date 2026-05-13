import re
import numpy as np
from typing import List, Dict, Any
from llm_providers import LLMProvider


class Chunks:
    def __init__(self, chunks: List[str], vectors: Dict[int, Any]):
        self.chunks = chunks
        self.vectors = vectors


class RAGEngine:
    def __init__(
        self,
        llm_provider: LLMProvider,
        chunk_size: int = 500,
        overlap: int = 50
    ):
        self.llm_provider = llm_provider
        self.chunk_size = chunk_size
        self.overlap = overlap

    def chunk_text(self, text: str) -> List[str]:
        """Split text into overlapping word-based chunks."""
        if not text or not text.strip():
            return []

        chunks = []
        words = text.split()
        step = max(1, self.chunk_size - self.overlap)

        for i in range(0, len(words), step):
            chunk_words = words[i:i + self.chunk_size]
            if chunk_words:
                chunks.append(" ".join(chunk_words))

        return chunks

    def fit_transform_chunks(self, chunks: List[str]) -> Dict[int, Any]:
        """Placeholder for real embeddings (TF-IDF, sentence-transformers, etc.)."""
        vectors = {i: np.random.rand(128) for i, _ in enumerate(chunks)}
        return vectors

    def get_answer(self, document_text: str, user_query: str) -> str:
        """Route the question to the configured LLM provider."""
        return self.llm_provider.generate(user_query, document_text)

    def get_source_chunks(self, answer_text: str) -> List[Dict[str, Any]]:
        """Extract source chunk indices if the model outputs '**Sources:** ...'."""
        source_re = re.compile(r'\*\*Sources:\*\*(.*)', re.DOTALL)
        match = source_re.search(answer_text)
        if match:
            sources = match.group(1).strip().split(", ")
            return [{
                'doc_name': 'document_name',
                'chunk_indices': [
                    int(index) for index in sources
                    if index.strip().isdigit()
                ]
            }]
        return []