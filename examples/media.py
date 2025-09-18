def calcular_media(lista):
    if not lista:
        raise ValueError("A lista não pode estar vazia.")
    return sum(lista) / len(lista)