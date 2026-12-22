# Crie um programa onde o usuário possa digitar sete valores numéricos e cadastre-os em uma lista única que mantenha separados os valores pares e ímpares.
# No final, mostre os valores pares e ímpares em ordem crescente.

tudo = [[], []]
# 1 = impar
# 2 = par

for c in range (1,8):
    numero = float(input('Digite um número: '))

    if numero % 2 == 0:
        tudo[1].append(numero)

    else:
        tudo[0].append(numero)

print(f'Os números ímpares digitados foram {tudo[0]} e os pares {tudo[1]}')

tudo[0].sort()
tudo[1].sort()

print(f'Os números ímpares organizados em ordem crescente: {tudo[0]}')
print(f'Os números pares organizados em ordem crescente: {tudo[1]}')