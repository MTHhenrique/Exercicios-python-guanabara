# Aprimore o desafio 93 para que ele funcione com vários jogadores, incluindo um sistema de visualização de detalhes do aproveitamento de cada jogador.

jogadores = []

while True:
    jogador = {}
    gols = []
    total = 0

    jogador['nome'] = input('Nome do jogador: ')
    partidas = int(input('Quantas partidas ele jogou? '))

    for c in range(0, partidas):
        quantidade = int(input(f'Quantos gols na partida {c + 1}? '))
        gols.append(quantidade)
        total = total + quantidade

    jogador['gols'] = gols
    jogador['total'] = total
    jogadores.append(jogador)

    resposta = input('Quer continuar? [S/N] ').upper()
    if resposta == 'N':
        break

print('\nLista de jogadores:')
for c in range(0, len(jogadores)):
    print(c, '-', jogadores[c]['nome'], '- Total de gols:', jogadores[c]['total'])

while True:
    codigo = int(input('\nVer detalhes de qual jogador? (999 para sair) '))

    if codigo == 999:
        break

    if codigo >= 0 and codigo < len(jogadores):
        print('Jogador:', jogadores[codigo]['nome'])
        for c in range(0, len(jogadores[codigo]['gols'])):
            print('Partida', c + 1, ':', jogadores[codigo]['gols'][c], 'gols')
        print('Total:', jogadores[codigo]['total'])
    else:
        print('Esse jogador não existe!')

print('Encerrando...')