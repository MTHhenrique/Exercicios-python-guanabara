# Crie um programa que leia o nome e o preço de vários produtos. O programa deverá perguntar se o usuário vai continuar ou não. No final, mostre:
# A) qual é o total gasto na compra.      B) quantos produtos custam mais de R$1000.       C) qual é o nome do produto mais barato. 


total = 0
mil = 0
menor = 0
barato = ''

while True:
    produto = input('Nome do produto: ')
    preco = float(input('Preço: R$'))

    total += preco

    if preco > 1000:
        mil += 1

    if menor == 0 or preco < menor:
        menor = preco
        barato = produto

    continuar = input('Quer continuar? [S/N] ').strip().upper()

    if continuar == 'N':
        break

print(f'O total gasto foi R${total:.2f}')
print(f'Existem {mil} produto(s) custando mais de R$1000')
print(f'O produto mais barato foi {barato}, custando R${menor:.2f}')