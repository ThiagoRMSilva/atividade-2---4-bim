################################################################
# Descrição: 5) Ler um vetor A com 6 reais. Construir B de modo que posições de índice ímpar de B recebam elementos de índice par de A e posições de índice par de B recebam elementos de índice ímpar de A. Apresentar A e B.
# Parâmetros de entrada: 6 valores reais.
# Valores de saída: Os vetores A e B.
# Autor: Thiago Rafael de Moura Silva
################################################################

A = []
for i in range(6):
    A.append(float(input(f"A[{i}]: ")))

B = [0.0] * 6
for i in range(6):
    if i % 2 == 1:      # índice ímpar de B <- índice par de A
        B[i] = A[i - 1]
    else:               # índice par de B <- índice ímpar de A
        B[i] = A[i + 1]

print("Vetor A:", A)
print("Vetor B:", B)
