################################################################
# Descrição: 2) Ler um vetor A com 30 inteiros e apresentar a quantidade de valores pares e ímpares.
# Parâmetros de entrada: 30 valores inteiros.
# Valores de saída: Quantidade de números pares e de números ímpares.
# Autor: Thiago Rafael de Moura Silva
################################################################

A = []
for i in range(30):
    A.append(int(input(f"Elemento {i + 1}: ")))

pares = sum(1 for x in A if x % 2 == 0)
impares = len(A) - pares

print("Quantidade de pares:", pares)
print("Quantidade de ímpares:", impares)
