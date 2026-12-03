################################################################
# Descrição: 4) Ler dois vetores A e B com 10 inteiros cada. Construir o vetor C com a soma dos quadrados dos elementos correspondentes de A e B. Apresentar C em ordem decrescente.
# Parâmetros de entrada: 10 inteiros para A e 10 inteiros para B.
# Valores de saída: Vetor C em ordem decrescente.
# Autor: Thiago Rafael de Moura Silva
################################################################

A = []
B = []
for i in range(10):
    A.append(int(input(f"A[{i}]: ")))
for i in range(10):
    B.append(int(input(f"B[{i}]: ")))

C = [A[i] ** 2 + B[i] ** 2 for i in range(10)]
C.sort(reverse=True)

print("Vetor C em ordem decrescente:", C)
