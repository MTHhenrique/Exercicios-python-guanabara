# Crie um programa que gerencie o aproveitamento de um jogador de futebol. O programa vai ler o nome do jogador e quantas partidas ele jogou. 
# Depois vai ler a quantidade de gols feitos em cada partida. 
# No final, tudo isso será guardado em um dicionário, incluindo o total de gols feitos durante o campeonato.

jogador = {}
gols = []

jogador['nome'] = input('Digite o nome do jogador: ').title()
partidas = int(input('Digite quantas partidas o jogador jogou: '))

for c in range(1, partidas + 1):
    gols.append(int(input(f'Quantos gols o jogador fez na {c}ª partida: ')))

jogador['gols'] = gols
jogador['total de gols'] = sum(gols)

print('\nDados do jogador: ')
for k, v in jogador.items():
    print(f'{k.title()}: {v}')