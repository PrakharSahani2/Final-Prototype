import requests


class LocalLLM:
    """
    Local LLM wrapper using Ollama.
    This file is the ONLY place that knows how inference happens.
    """

    def __init__(self, model_name: str = "phi3:mini"):
        self.model = model_name
        self.url = "http://127.0.0.1:11434/api/generate"

    def generate(self, prompt: str) -> str:
        payload = {
    "model": self.model,
    "prompt": prompt,
    "stream": False,
    "format": "json",  # 🔥 VERY IMPORTANT
    "options": {
        "temperature": 0.2,
        "num_predict": 200,
    },
}

        

        response = requests.post(self.url, json=payload, timeout=120)
        response.raise_for_status()

        return response.json()["response"].strip()
