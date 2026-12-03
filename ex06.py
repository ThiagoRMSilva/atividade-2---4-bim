################################################################
# Descrição: 6) Ler vetor A (10 strings) e vetor B (15 strings). Construir C como a junção de A e B (25 elementos). Apresentar C em ordem decrescente.
# Parâmetros de entrada: 10 strings para A e 15 strings para B.
# Valores de saída: Vetor C (25 strings) em ordem decrescente.
# Autor: Thiago Rafael de Moura Silva
################################################################

A = []
B = []
for i in range(10):
    A.append(input(f"A[{i}]: "))
for i in range(15):
    B.append(input(f"B[{i}]: "))

C = A + B
C.sort(reverse=True)

print("Vetor C em ordem decrescente:", C)
