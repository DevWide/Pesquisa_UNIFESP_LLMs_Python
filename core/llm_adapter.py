from google import genai
from openai import OpenAI
from config import (
    LLM_PROVIDER, GOOGLE_API_KEY, OPENAI_API_KEY,
    GEMINI_MODEL, OPENAI_MODEL, TEMPERATURE, MAX_TOKENS
)

class LLMAdapter:
    def __init__(self, provider: str = LLM_PROVIDER):
        self.provider = provider
        if provider == "gemini":
            self.client = genai.Client(api_key=GOOGLE_API_KEY)
        elif provider == "openai":
            self.client = OpenAI(api_key=OPENAI_API_KEY)
        else:
            raise ValueError(f"Provedor inválido: {provider}")

    def enviar(self, system_prompt: str, user_input: str) -> str:
        if self.provider == "gemini":
            prompt = f"{system_prompt}\n\n---\nEntrada:\n{user_input}"
            response = self.client.models.generate_content(
                model=GEMINI_MODEL,
                contents=prompt,
            )
            return response.text
        elif self.provider == "openai":
            response = self.client.chat.completions.create(
                model=OPENAI_MODEL,
                temperature=TEMPERATURE,
                max_tokens=MAX_TOKENS,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user",   "content": user_input},
                ]
            )
            return response.choices[0].message.content

    def nome_modelo(self) -> str:
        return GEMINI_MODEL if self.provider == "gemini" else OPENAI_MODEL