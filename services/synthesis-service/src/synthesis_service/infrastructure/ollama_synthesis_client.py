import requests
import time

from synthesis_service.config.config import config


class OllamaClient:
    def __init__(self):
        self.base_url = config.OLLAMA_BASE_URL
        self.model = config.OLLAMA_MODEL
        self.timeout = config.TIMEOUT_SECONDS
        self.max_retries = config.MAX_RETRY_ATTEMPTS

    def _call_with_retry(self, payload: dict, retries: int = None) -> dict:
        if retries is None:
            retries = self.max_retries
            
        for attempt in range(retries):
            try:
                response = requests.post(
                    f"{self.base_url}/api/generate",
                    json=payload,
                    timeout=self.timeout + (attempt * 30)
                )
                response.raise_for_status()
                return response.json()
            except (requests.exceptions.Timeout, requests.exceptions.ConnectionError) as e:
                wait_time = 2 ** attempt
                print(f"[RETRY {attempt+1}/{retries}] {e}. Waiting {wait_time}s...")
                time.sleep(wait_time)
                if attempt == retries - 1:
                    raise
            except Exception as e:
                print(f"[ERROR] {e}")
                raise

    def call_json(self, system_prompt: str, user_prompt: str) -> str:
        user_prompt = self._truncate_prompt(user_prompt)
        
        payload = {
            "model": self.model,
            "system": system_prompt,
            "prompt": user_prompt,
            "format": "json",
            "stream": False,
            "options": {"temperature": 0.2, "num_predict": 512}
        }
        response = self._call_with_retry(payload)
        return response["response"]

    def call_text(self, system_prompt: str, user_prompt: str) -> str:
        user_prompt = self._truncate_prompt(user_prompt)
        
        payload = {
            "model": self.model,
            "system": system_prompt,
            "prompt": user_prompt,
            "stream": False,
            "options": {"temperature": 0.3, "num_predict": 768}
        }
        response = self._call_with_retry(payload)
        return response["response"]

    def _truncate_prompt(self, prompt: str, max_chars: int = 3000) -> str:
        if len(prompt) > max_chars:
            print(f"[WARN] Prompt length {len(prompt)} > {max_chars}. Truncating...")
            return prompt[:max_chars] + "\n\n[TEKS DIPOTONG KARENA PANJANG]"
        return prompt


ollama_client = OllamaClient()


def call_ollama_json(system_prompt: str, user_prompt: str) -> str:
    return ollama_client.call_json(system_prompt, user_prompt)


def call_ollama_text(system_prompt: str, user_prompt: str) -> str:
    return ollama_client.call_text(system_prompt, user_prompt)