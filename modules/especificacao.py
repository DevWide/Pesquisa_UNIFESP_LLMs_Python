from core.llm_adapter import LLMAdapter

PROMPT_SRS = """
Você é um especialista em Engenharia de Requisitos seguindo o padrão IEEE 830.
Gere um documento SRS estruturado com as seções:
1. Introdução (Propósito, Escopo, Definições)
2. Descrição Geral (Perspectiva, Funções, Restrições)
3. Requisitos Específicos (Funcionais e Não-Funcionais)
4. Critérios de Aceite
Seja formal, preciso e siga o padrão IEEE 830.
"""

PROMPT_USER_STORIES = """
Você é um analista ágil especialista em Engenharia de Requisitos.
Converta os requisitos fornecidos em User Stories:
"Como [usuário], quero [funcionalidade] para [benefício]."
Para cada User Story adicione:
- Critérios de aceite (Given/When/Then)
- Prioridade: Alta | Média | Baixa
- Estimativa: P | M | G
"""

class EspecificacaoModule:
    def __init__(self, provider: str = None):
        self.llm = LLMAdapter(provider) if provider else LLMAdapter()

    def gerar_srs(self, texto: str) -> str:
        return self.llm.enviar(PROMPT_SRS, texto)

    def gerar_user_stories(self, texto: str) -> str:
        return self.llm.enviar(PROMPT_USER_STORIES, texto)
