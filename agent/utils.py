def ler_codigo(caminho_arquivo: str) -> str:
    with open(caminho_arquivo, "r", encoding="utf-8") as f:
        return f.read()

def salvar_arquivo(nome: str, conteudo: str, pasta_destino: str = "tests") -> None:
    caminho = f"{pasta_destino}/test_{nome}.py"
    with open(caminho, "w", encoding="utf-8") as f:
        f.write(conteudo)