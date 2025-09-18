import sys
import os
from agent.generator import gerar_testes

def ler_codigo(caminho_arquivo: str) -> str:
    """Lê o conteúdo de um arquivo Python."""
    if not os.path.exists(caminho_arquivo):
        raise FileNotFoundError(f"Arquivo não encontrado: {caminho_arquivo}")
    with open(caminho_arquivo, "r", encoding="utf-8") as f:
        return f.read()

def salvar_arquivo(nome: str, conteudo: str) -> None:
    """Salva o conteúdo gerado em um arquivo de teste dentro da pasta 'tests'."""
    os.makedirs("tests", exist_ok=True)
    caminho = os.path.join("tests", f"test_{nome}.py")
    with open(caminho, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print(f"✅ Arquivo de teste gerado: {caminho}")

def main():
    if len(sys.argv) < 2:
        print("❌ Uso: python main.py <caminho_para_arquivo_exemplo.py>")
        sys.exit(1)

    caminho = sys.argv[1]
    nome_funcao = os.path.basename(caminho).replace(".py", "")

    try:
        codigo = ler_codigo(caminho)
        testes = gerar_testes(codigo, nome_funcao)
        salvar_arquivo(nome_funcao, testes)
    except Exception as e:
        print(f"❌ Erro: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()