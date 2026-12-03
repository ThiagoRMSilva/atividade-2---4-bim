################################################################
# Descrição: 3) Ler 15 inteiros no vetor A. Construir o vetor B com o fatorial de cada elemento de A. Apresentar B em ordem crescente.
# Parâmetros de entrada: 15 valores inteiros não negativos.
# Valores de saída: Vetor B (fatoriais) em ordem crescente.
# Autor: Thiago Rafael de Moura Silva
################################################################

def fatorial(n):
    resultado = 1
    for i in range(2, n + 1):
        resultado *= i
    return resultado


A = []
for i in range(15):
    while True:
        n = int(input(f"Elemento {i + 1} (inteiro >= 0): "))
        if n >= 0:
            break
        print("Fatorial não definido para negativos.")
    A.append(n)

B = [fatorial(x) for x in A]
B.sort()

print("Vetor B em ordem crescente:", B)
