# Crie um programa onde o usuário possa digitar vários valores numéricos e cadastre-os em uma lista. Caso o número já exista lá dentro, ele não será adicionado. 
# No final, serão exibidos todos os valores únicos digitados, em ordem crescente.

lista = []

while True:
    novo = float(input('Digite um número: '))

    if novo not in lista:
        lista.append(novo)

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

lista.sort()
print(f'Os valores únicos em ordem crescente são: {lista}')