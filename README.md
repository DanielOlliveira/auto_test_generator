# Auto Test Generator

Projeto Python que utiliza **LangChain + Azure OpenAI** para gerar automaticamente testes unitários com base em funções Python. Ideal para desenvolvedores que desejam acelerar a cobertura de testes em projetos reais.

---

## Funcionalidades

- Geração automática de testes compatíveis com `pytest`
- Integração com Azure OpenAI via LangChain
- Suporte a múltiplas funções de exemplo
- Estrutura modular e extensível

---

## Estrutura do Projeto

auto_test_generator/
├── agent/                 # Lógica principal do agente
│   ├── __init__.py
│   ├── generator.py       # Lógica principal de geração de testes
│   └── utils.py           # Funções auxiliares (ex: leitura de código)
├── examples/              # Funções de exemplo para teste
│   ├── validador_palindromo.py
│   ├── fatorial.py
│   └── media.py
├── tests/                 # Esta pasta inicialmente estará vazia
│   ├── test_validador_palindromo.py  # Gerado automaticamente
│   ├── test_fatorial.py   # Gerado automaticamente
│   └── test_media.py      # Gerado automaticamente
├── .env.example           # Placeholder para chave da Azure OpenAI
├── README.md              # Este arquivo
├── main.py                # Interface principal para rodar o agente
└── requirements.txt       # Dependências do projeto



---

## Instalação

```bash
# Clone o repositório
git clone https://github.com/DanielOlliveira/auto_test_generator.git
cd auto_test_generator

Ambiente virtual (recomendado)

# Crie o ambiente virtual
python -m venv venv

# Ative o ambiente virtual
# Windows (cmd)
venv\Scripts\activate

# Windows (PowerShell)
venv\Scripts\Activate.ps1

# Linux/macOS
source venv/bin/activate


# Instale as dependências
pip install -r requirements.txt

#Configuração do .env
#Copie o arquivo de exemplo:
copy .env.example .env

# Abra o arquivo .env em um editor de texto e preencha com suas credenciais do Azure OpenAI
### Exemplo de configuração do `.env`

```dotenv
#Importante: Fica claro aqui que esses valores são fictícios e que o usuário deve substituir com os dados reais do portal
Azure.
AZURE_OPENAI_API_KEY=sk-abc123def456ghi789
AZURE_OPENAI_ENDPOINT=https://meu-recurso.openai.azure.com/
AZURE_OPENAI_DEPLOYMENT_NAME=gpt-35-turbo
AZURE_OPENAI_API_VERSION=2023-07-01-preview


## Como usar

```bash
python main.py examples/fatorial.py

O teste será salvo automaticamente em tests/test_fatorial.py


Observações
Este projeto foi desenvolvido por mim com fins educacionais e demonstração técnica. O uso do Azure OpenAI requer uma 
assinatura com cota liberada.
💡 Caso você não tenha acesso ao Azure OpenAI, pode adaptar o projeto para usar a API da OpenAI padrão. Basta 
substituir o modelo AzureChatOpenAI por ChatOpenAI e configurar o .env com OPENAI_API_KEY.


## 🤝 Contribuições

Sugestões, melhorias e pull requests são bem-vindos!  
Sinta-se à vontade para abrir uma issue ou contribuir com novos exemplos de funções.

## 📄 Licença

Este projeto está sob a licença MIT.