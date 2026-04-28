import os
import requests
from dotenv import load_dotenv
from src.llm_client import LLMClient

load_dotenv()


class SupportTool:
    name = "support"
    description = "Служба поддержки пользователей"

    def __init__(self, domain: str):
        self.domain = domain

    def can_handle(self, message: str) -> bool:
        llm = LLMClient()
        res = llm.ask(f"Запрос: {message}\nОтносится ли он к теме '{self.domain}'? Ответь yes/no")
        return 'yes' in res

    def run(self, message: str) -> str:
        llm = LLMClient()


        prompt = f"""
    Ты — агент службы поддержки малого бизнеса.

    Твоя задача:
    - Отвечать ТОЛЬКО в рамках следующей сферы: "{self.domain}"
    - Если вопрос НЕ относится к этой сфере — вежливо откажись и скажи, что ты работаешь только с этой тематикой
    - Не придумывай информацию вне контекста бизнеса
    - Отвечай кратко и по делу
    - Если вопрос по теме отвечай вежливо да и говори, что ты выполнишь действия пользователя

    Запрос пользователя:
    {message}

    Ответ:
    """

        try:
            response = llm.ask(prompt)
            return response.strip()

        except Exception:
            return "Произошла ошибка при обработке запроса. Попробуйте позже."
