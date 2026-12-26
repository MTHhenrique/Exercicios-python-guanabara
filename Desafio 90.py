# Faça um programa que leia nome e média de um aluno, guardando também a situação em um dicionário. No final, mostre o conteúdo da estrutura na tela.

dicionario = {}

aluno = input('Digite o nome do aluno: ').title()
media = float(input('Digite a média do aluno: '))

dicionario['aluno'] = aluno
dicionario['media'] = media

if media >= 7:
    situacao = 'aprovado'
else:
    situacao = 'reprovado'

dicionario['situacao'] = situacao

for k, v in dicionario.items():
    print(f'{k}: {v}')