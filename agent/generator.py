import os
from dotenv import load_dotenv
from langchain.chat_models import AzureChatOpenAI
from langchain.prompts import ChatPromptTemplate

# Carrega variáveis do .env
load_dotenv()

# Validação das variáveis de ambiente
required_vars = [
    "AZURE_OPENAI_API_KEY",
    "AZURE_OPENAI_ENDPOINT",
    "AZURE_OPENAI_DEPLOYMENT_NAME",
    "AZURE_OPENAI_API_VERSION"
]

for var in required_vars:
    if not os.getenv(var):
        raise EnvironmentError(f"Variável de ambiente {var} não está definida.")

# Instancia o modelo da Azure OpenAI
llm = AzureChatOpenAI(
    openai_api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    openai_api_base=os.getenv("AZURE_OPENAI_ENDPOINT"),
    deployment_name=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME"),
    openai_api_version=os.getenv("AZURE_OPENAI_API_VERSION")
)

def gerar_testes(codigo_fonte: str, nome_funcao: str) -> str:
    # Mensagem do usuário separada para facilitar manutenção
    mensagem_usuario = f"""
Receba o seguinte código Python:

{codigo_fonte}

Gere um arquivo de teste compatível com pytest, contendo:
- import pytest
- funções def test_* para cenários de sucesso e falha
- nomeie o arquivo como test_{nome_funcao}.py
"""

    # Criação do prompt
    prompt_template = ChatPromptTemplate.from_messages([
        ("system", "Você é um gerador de testes unitários em Python."),
        ("human", mensagem_usuario)
    ])

    # Executa a cadeia de geração
    chain = prompt_template | llm
    resposta = chain.invoke({})

    return resposta.content