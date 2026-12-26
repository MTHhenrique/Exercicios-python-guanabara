# Crie um programa que leia nome, sexo e idade de várias pessoas, guardando os dados de cada pessoa em um dicionário e todos os dicionários em uma lista. 
# No final, mostre: A) Quantas pessoas foram cadastradas B) A média de idade C) Uma lista com as mulheres D) Uma lista de pessoas com idade acima da média

pessoas = []
soma_idades = 0

while True:
    pessoa = {}
    pessoa['nome'] = input('Digite o nome: ').strip().title()

    while True:
        pessoa['sexo'] = input('Digite o sexo [M/F]: ').strip().upper()
        if pessoa['sexo'] in ('M', 'F'):
            break
        print('Resposta inválida! Digite M ou F.')

    pessoa['idade'] = int(input('Digite a idade: '))
    soma_idades += pessoa['idade']
    pessoas.append(pessoa)

    while True:
        escolha = input('Deseja continuar [Y/N]? ').strip().upper()
        if escolha in ('Y', 'N'):
            break
        print('Resposta inválida! Digite Y ou N.')

    if escolha == 'N':
        break

media = soma_idades / len(pessoas)

print(f'\nA) Pessoas cadastradas: {len(pessoas)}')
print(f'B) Média de idade: {media:.1f} anos')

print('C) Mulheres:')
for p in pessoas:
    if p['sexo'] == 'F':
        print(f"   {p['nome']}, {p['idade']} anos")

print('D) Pessoas com idade acima da média:')
for p in pessoas:
    if p['idade'] > media:
        print(f"   {p['nome']}, {p['sexo']}, {p['idade']} anos")