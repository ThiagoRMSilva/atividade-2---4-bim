################################################################
# Descrição: 7) Ler vetores A e B com 15 inteiros. C[i] = somatório de 1 até A[i]; D[i] = fatorial de B[i]. E[i] = (C[i] - D[i]) - (A[i] + B[i]). Apresentar E em ordem crescente.
# Parâmetros de entrada: 15 inteiros não negativos para A e 15 para B.
# Valores de saída: Vetor E em ordem crescente.
# Autor: Thiago Rafael de Moura Silva
################################################################

def fatorial(n):
    resultado = 1
    for i in range(2, n + 1):
        resultado *= i
    return resultado


def somatorio(n):
    return sum(range(1, n + 1))


def ler_vetor(nome, tamanho):
    v = []
    for i in range(tamanho):
        while True:
            n = int(input(f"{nome}[{i}] (inteiro >= 0): "))
            if n >= 0:
                break
            print("Digite um valor não negativo.")
        v.append(n)
    return v


A = ler_vetor("A", 15)
B = ler_vetor("B", 15)

C = [somatorio(x) for x in A]
D = [fatorial(x) for x in B]
E = [(C[i] - D[i]) - (A[i] + B[i]) for i in range(15)]
E.sort()

print("Vetor E em ordem crescente:", E)
