def fatorial(n):
    if not isinstance(n, int) or n < 0:
        raise ValueError("O número deve ser um inteiro não-negativo.")
    if n == 0 or n == 1:
        return 1
    return n * fatorial(n - 1)