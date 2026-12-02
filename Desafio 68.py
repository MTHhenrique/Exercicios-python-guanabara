# Faça um programa que jogue par ou ímpar com o computador.
# O jogo só será interrompido quando o jogador perder, mostrando o total de vitórias consecutivas que ele conquistou no final do jogo. 


from random import randint

vitorias = 0

while True:
    computador = randint(0, 10)
    jogador = int(input('Digite um valor: '))
    escolha = input('Par ou Ímpar? [P/I] ').strip().upper()

    soma = jogador + computador

    print(f'Você jogou {jogador} e o computador {computador}. Total: {soma}')

    if soma % 2 == 0:
        resultado = 'P'
    else:
        resultado = 'I'

    if escolha == resultado:
        vitorias += 1
        print('Você venceu! Vamos jogar novamente.')
    else:
        print('Você perdeu!')
        break

print(f'GAME OVER! Você venceu {vitorias} vez(es) consecutivas.')
