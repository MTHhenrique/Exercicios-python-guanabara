# Crie um programa que leia o nome completo de uma pessoa e mostre:
# O nome com todas as letras maiúsculas e minúsculas.
# Quantas letras ao todo (sem considerar espaços).
# Quantas letras tem o primeiro nome.

nome = input('Digite seu nome completo: ')

maiusculo = nome.upper()
minusculo = nome.lower()
print(f'{maiusculo}\n{minusculo}')

nome = nome.split()
primeiro_nome = nome[0]
contagem = len(primeiro_nome)
print(f'{primeiro_nome} tem {contagem}')

nome = ''.join(nome)
contagem = len(nome)
print(f'Seu nome tem {contagem} letras')