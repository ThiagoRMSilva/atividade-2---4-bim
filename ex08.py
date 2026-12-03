################################################################
# Descrição: 8) Ler um vetor A com 10 inteiros. Construir a matriz C (10x3): coluna 1 = A+5, coluna 2 = fatorial de A, coluna 3 = quadrado de A. Apresentar C.
# Parâmetros de entrada: 10 valores inteiros não negativos.
# Valores de saída: Matriz C com 10 linhas e 3 colunas.
# Autor: Thiago Rafael de Moura Silva
################################################################

def fatorial(n):
    resultado = 1
    for i in range(2, n + 1):
        resultado *= i
    return resultado


A = []
for i in range(10):
    while True:
        n = int(input(f"A[{i}] (inteiro >= 0): "))
        if n >= 0:
            break
        print("Digite um valor não negativo.")
    A.append(n)

C = [[x + 5, fatorial(x), x ** 2] for x in A]

print("Matriz C (A+5 | fatorial | quadrado):")
for linha in C:
    print(linha)
