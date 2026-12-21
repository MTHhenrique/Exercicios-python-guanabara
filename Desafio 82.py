# Crie um programa que vai ler vários números e colocar em uma lista. Depois disso, crie duas listas extras que vão conter apenas os valores pares e os valores ímpares digitados, respectivamente. Ao final, mostre o conteúdo das três listas geradas.

lista = []
pares = []
impares = []

while True:
    novo = int(input('Digite um número: '))
    lista.append(novo)

    if novo % 2 == 0:
        pares.append(novo)
    else:
        impares.append(novo)

    while True:
        escolha = input('Deseja continuar [Y/N]? ').strip().upper()

        if escolha == 'Y':
            print('Continuando...')
            break
        elif escolha == 'N':
            print('Encerrando...')
            break
        else:
            print('Resposta inválida! Digite Y ou N.')

    if escolha == 'N':
        break

print(f'Lista completa: {lista}')
print(f'Lista de pares: {pares}')
print(f'Lista de ímpares: {impares}')