import json
from core.llm_adapter import LLMAdapter

PROMPT_VALIDACAO = """
You are an expert Requirements Engineer. Analyze the software requirements below and identify quality problems.

For EACH requirement found, evaluate if it has any of these problems:
- AMBIGUIDADE: vague terms, subjective expressions, multiple interpretations possible (e.g. "quickly", "secure", "easy", "adequate", "acceptable")
- INCOMPLETUDE: missing essential information, undefined scope or actors
- CONFLITO: contradiction with another requirement in the list
- INCONSISTENCIA: inconsistent terminology or format

Return ONLY a valid JSON object with this exact structure, no markdown, no extra text:
{
  "problemas": [
    {
      "id_requisito": "REQ-01",
      "tipo": "AMBIGUIDADE",
      "descricao": "clear description of the problem found",
      "sugestao": "how to fix it"
    }
  ],
  "resumo": {
    "total_analisados": 30,
    "total_problemas": 0,
    "ambiguidades": 0,
    "conflitos": 0,
    "incompletudes": 0,
    "inconsistencias": 0
  }
}

Important: if a requirement has NO problems, do NOT include it in the problemas list.
Fill the resumo counts accurately based on the problemas list.
"""

class ValidacaoModule:
    def __init__(self, provider: str = None):
        self.llm = LLMAdapter(provider) if provider else LLMAdapter()

    def validar(self, requisitos: list) -> dict:
        texto = "\n".join(f"REQ-{i+1:02d}: {r}" for i, r in enumerate(requisitos))
        resposta = self.llm.enviar(PROMPT_VALIDACAO, texto)

        limpa = resposta.strip()
        if "```json" in limpa:
            limpa = limpa.split("```json")[1]
        if "```" in limpa:
            limpa = limpa.split("```")[0]
        limpa = limpa.strip()

        try:
            resultado = json.loads(limpa)
        except json.JSONDecodeError:
            resultado = {"raw": resposta, "erro": "Não foi possível parsear JSON"}

        resultado["modelo_usado"] = self.llm.nome_modelo()
        resultado["provider"]     = self.llm.provider
        return resultado

    def validar_arquivo(self, caminho: str) -> dict:
        with open(caminho, encoding="utf-8") as f:
            requisitos = [l.strip() for l in f if l.strip()]
        return self.validar(requisitos)
