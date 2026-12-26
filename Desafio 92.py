# Crie um programa que leia nome, ano de nascimento e carteira de trabalho e cadastre-o (com idade) em um dicionário. 
# Se por acaso a CTPS for diferente de ZERO, o dicionário receberá também o ano de contratação e o salário. 
# Calcule e acrescente, além da idade, com quantos anos a pessoa vai se aposentar.

from datetime import date

dados = {}

nome = input('Digite seu nome: ').title()
nascimento = int(input('Digite o ano de nascimento: '))
carteira = int(input('Digite a numeração da carteira de trabalho: '))

ano_atual = date.today().year
idade = ano_atual - nascimento

dados['nome'] = nome
dados['nascimento'] = nascimento
dados['idade'] = idade
dados['carteira'] = carteira

if carteira != 0:
    contratacao = int(input('Digite o ano da contratação: '))
    dados['contratacao'] = contratacao
    salario = float(input('Digite o seu salário: '))
    dados['salario'] = salario

    tempo_empresa = ano_atual - contratacao
    falta = 35 - tempo_empresa
    aposentadoria = idade + falta
    dados['idade de aposentadoria'] = aposentadoria


print('Seus dados: ')

for k, v in dados.items():
    print(f'{k.title()}: {v}')