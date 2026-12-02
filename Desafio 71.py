# Crie um programa que simule o funcionamento de um caixa eletrônico. No início, pergunte ao usuário qual será o valor a ser sacado (número inteiro) e o programa vai informar quantas cédulas de cada valor serão entregues.
# OBS: considere que o caixa possui cédulas de R$50, R$20, R$10 e R$1.

while True:
    valor = int(input('Quanto deseja sacar? '))

    notas50 = valor // 50
    valor = valor % 50

    notas20 = valor // 20
    valor = valor % 20

    notas10 = valor // 10
    valor = valor % 10

    notas1 = valor // 1
    valor = valor % 1

    print(f'Total de notas de R$50: {notas50}')
    print(f'Total de notas de R$20: {notas20}')
    print(f'Total de notas de R$10: {notas10}')
    print(f'Total de notas de R$1: {notas1}')

    escolha = input('Deseja sacar um novo valor? ').strip().upper()
    if escolha == 'S':
        print('...')

    else:
        print('Encerrando atendimento...')
        break