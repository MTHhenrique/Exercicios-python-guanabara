# Faça um programa que leia um número de 0 a 9999 e mostre na tela cada um dos dígitos separados.

numero = input('Digite um número de 0 a 9999: ')

print(f'Unidade: {numero[-1]}')
print(f'Dezena: {numero[-2]}')
print(f'Centena: {numero[-3]}')
print(f'Milhar: {numero[-4]}')