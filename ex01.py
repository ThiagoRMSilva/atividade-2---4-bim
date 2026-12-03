################################################################
# Descrição: 1) Ler 25 temperaturas em Celsius (vetor A) e construir o vetor B com as temperaturas convertidas para Fahrenheit. Apresentar A e B.
# Parâmetros de entrada: 25 valores reais (graus Celsius).
# Valores de saída: Os vetores A (Celsius) e B (Fahrenheit).
# Autor: Thiago Rafael de Moura Silva
################################################################

A = []
for i in range(25):
    A.append(float(input(f"Temperatura {i + 1} (°C): ")))

B = [c * 9 / 5 + 32 for c in A]

print("Vetor A (Celsius):", A)
print("Vetor B (Fahrenheit):", B)
