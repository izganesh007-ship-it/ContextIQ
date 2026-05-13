from abc import ABC, abstractmethod
import requests


class LLMProvider(ABC):
    @abstractmethod
    def generate(self, prompt: str, context: str) -> str:
        pass


class OllamaProvider(LLMProvider):
    def __init__(self, base_url: str, model: str):
        self.base_url = base_url.rstrip("/")
        self.model = model

    def generate(self, prompt: str, context: str) -> str:
        full_prompt = (
            f"Answer the following question using ONLY the provided context. "
            f"If the answer is not in the context, say 'I cannot find the answer in the provided document.'\n\n"
            f"Question: {prompt}\n\n"
            f"Context:\n{context}"
        )

        payload = {
            "model": self.model,
            "prompt": full_prompt,
            "stream": False,
            "options": {"temperature": 0.3, "num_predict": 1024}
        }

        try:
            response = requests.post(
                f"{self.base_url}/api/generate",
                json=payload,
                timeout=120
            )
            response.raise_for_status()
            return response.json().get("response", "").strip()
        except requests.exceptions.ConnectionError:
            raise ConnectionError(
                f"Cannot connect to Ollama at {self.base_url}. "
                "Run 'ollama serve' in your terminal."
            )
        except requests.exceptions.HTTPError as e:
            raise RuntimeError(f"Ollama API error: {e.response.text}")


class OpenAIProvider(LLMProvider):
    def __init__(self, api_key: str, base_url: str, model: str):
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")
        self.model = model

    def generate(self, prompt: str, context: str) -> str:
        try:
            import openai
        except ImportError:
            raise ImportError("OpenAI support requires: pip install openai")

        if not self.api_key:
            raise ValueError("OPENAI_API_KEY is not configured.")

        client = openai.OpenAI(api_key=self.api_key, base_url=self.base_url)

        full_prompt = (
            f"Answer the following question using ONLY the provided context. "
            f"If the answer is not in the context, say 'I cannot find the answer in the provided document.'\n\n"
            f"Question: {prompt}\n\n"
            f"Context:\n{context}"
        )

        try:
            response = client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a helpful document assistant."},
                    {"role": "user", "content": full_prompt}
                ],
                temperature=0.3,
                max_tokens=1024
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            raise RuntimeError(f"OpenAI API error: {str(e)}")