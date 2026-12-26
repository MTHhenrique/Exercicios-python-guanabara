# Crie um programa onde 4 jogadores joguem um dado e tenham resultados aleatórios. Guarde esses resultados em um dicionário em Python. 
# No final, coloque esse dicionário em ordem, sabendo que o vencedor tirou o maior número no dado.

from random import randint

dicionario = {}
ordenado = {}

dicionario['jogador 1'] = randint(1, 6)
dicionario['jogador 2'] = randint(1, 6)
dicionario['jogador 3'] = randint(1, 6)
dicionario['jogador 4'] = randint(1, 6)

for k, v in dicionario.items():
    print(f'{k.title()} tirou {v}')

for numero in range(6, 0, -1):
    for k, v in dicionario.items():
        if v == numero:
            ordenado[k] = v

print('\nRanking:')
posicao = 1

for k, v in ordenado.items():
    print(f'{posicao}º lugar: {k.title()} com {v}')
    posicao = posicao + 1