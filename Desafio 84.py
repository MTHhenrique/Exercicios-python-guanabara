# Faça um programa que leia nome e peso de várias pessoas,guardando tudo em uma lista. No final, mostre:
# A) Quantas pessoas foram cadastradas.     B) Uma listagem com as pessoas mais pesadas.         C) Uma listagem com as pessoas mais leves.

l1 = []
l2 = []

while True:
    l1 = []
    nome = input('Digite o nome: ')
    l1.append(nome)
    peso = float(input('Digite o peso: '))
    l1.append(peso)
    l2.append(l1[:])

    while True:
        escolha = input('Deseja continuar [S/N]? ').strip().upper()

        if escolha == 'S':
            print('Continuando...')
            break
        elif escolha == 'N':
            print('Encerrando...')
            break
        else:
            print('Resposta inválida! Digite S ou N.')

    if escolha == 'N':
        break

print(f'Foram cadastradas {len(l2)} pessoas')

maior = menor = l2[0][1]

for pessoa in l2:
    if pessoa[1] > maior:
        maior = pessoa[1]
    if pessoa[1] < menor:
        menor = pessoa[1]

print(f'O maior peso foi {maior} kg. Peso de:', end=' ')

for pessoa in l2:
    if pessoa[1] == maior:
        print(pessoa[0], end=' ')

print(f'\nO menor peso foi {menor} kg. Peso de:', end=' ')

for pessoa in l2:
    if pessoa[1] == menor:
        print(pessoa[0], end=' ')