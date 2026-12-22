# Aprimore o desafio anterior, mostrando no final: A) A soma de todos os valores pares digitados. B) A soma dos valores da terceira coluna. C) O maior valor da segunda linha.

matriz = [[0 for coluna in range(3)] for linha in range(3)]
soma_pares = soma_coluna = 0

for l in range(3):
    for c in range(3):
        matriz[l][c] = int(input(f"Digite um valor para a posição [{l}][{c}]: "))

print("\nMatriz 3x3:")
for l in range(3):
    for c in range(3):
        print(f"[{matriz[l][c]:^5}]", end=" ")
        if matriz[l][c] % 2 == 0:
            soma_pares += matriz[l][c]
    print()

for l in range(3):
    soma_coluna += matriz[l][2]

maior_linha = max(matriz[1])

print(f"\nA) Soma dos valores pares: {soma_pares}")
print(f"B) Soma dos valores da terceira coluna: {soma_coluna}")
print(f"C) Maior valor da segunda linha: {maior_linha}")