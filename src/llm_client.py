import requests
import os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("MWS_API_KEY")
URL = os.getenv("MWS_BASE_URL")
MODEL = os.getenv("MWS_MODEL")

if not API_KEY:
    raise RuntimeError("Не найден MWS_API_KEY — заполните ячейку выше")
if not URL:
    raise RuntimeError("Не найден MWS_BASE_URL — заполните ячейку выше")
if not MODEL:
    raise RuntimeError("Не найден MWS_MODEL — заполните ячейку выше")

class LLMClient:
    def __init__(self, endpoint: str = URL, api_key: str = API_KEY, model: str = MODEL, history_enabled: bool = False):
        self.endpoint = endpoint
        self.api_key = api_key
        self.model = model
        self.history_enabled = history_enabled
        self.messages = []

    def reset_history(self):
        self.messages = []

    def ask(self, prompt: str):
        if self.history_enabled:
            self.messages.append({"role": "user", "content": prompt})
            messages = self.messages
        else:
            messages = [{"role": "user", "content": prompt}]

        payload = {
            "model": self.model,
            "messages": messages
        }

        # ИСПРАВЛЕНО: используем Bearer token вместо api-key
        headers = {
            "Authorization": f"Bearer {self.api_key}",  # ← Изменено здесь
            "Content-Type": "application/json"
        }

        response = requests.post(
            self.endpoint,
            headers=headers,
            json=payload
        )

        # Детальная информация об ошибке
        if response.status_code != 200:
            print(f"Error {response.status_code}: {response.text}")

        response.raise_for_status()

        answer = response.json()["choices"][0]["message"]["content"]

        if self.history_enabled:
            self.messages.append({"role": "assistant", "content": answer})
        return answer

