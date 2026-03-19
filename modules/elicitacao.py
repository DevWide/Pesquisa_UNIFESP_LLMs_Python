from core.llm_adapter import LLMAdapter

PROMPT_PERGUNTAS = """
Você é um analista sênior de Engenharia de Requisitos.
Com base na descrição do domínio fornecida, gere perguntas de elicitação
para uma entrevista com stakeholders. Cubra obrigatoriamente:
- Funcionalidades essenciais do sistema
- Requisitos não-funcionais (desempenho, segurança, usabilidade)
- Restrições técnicas e de negócio
- Critérios de aceite
- Casos de uso alternativos e de exceção
Formate como lista numerada de perguntas claras e objetivas.
"""

PROMPT_EXTRAIR = """
Você é um analista sênior de Engenharia de Requisitos.
Extraia todos os requisitos funcionais e não-funcionais do texto fornecido.
- Requisitos funcionais: [RF-01], [RF-02], ...
- Requisitos não-funcionais: [RNF-01], [RNF-02], ...
- Cada requisito deve começar com "O sistema deve..."
Ao final, informe o total de RF e RNF encontrados.
"""

class ElicitacaoModule:
    def __init__(self, provider: str = None):
        self.llm = LLMAdapter(provider) if provider else LLMAdapter()

    def gerar_perguntas(self, descricao: str) -> str:
        return self.llm.enviar(PROMPT_PERGUNTAS, descricao)

    def extrair_requisitos(self, texto: str) -> str:
        return self.llm.enviar(PROMPT_EXTRAIR, texto)
