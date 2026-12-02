# Crie um programa que leia números inteiros pelo teclado. O programa só vai parar quando o usuário digitar o valor 999, que é a condição de parada. 
# No final, mostre quantos números foram digitados e qual foi a soma entre elas (desconsiderando o flag).

digitado = 0
quantidade = 0
soma = 0

while True:
    digitado = int(input('Digite um número: '))

    if digitado == 999:
        break

    elif digitado != 999:
        quantidade += 1
        soma += digitado

print(f'Você digitou {quantidade} número(s) e a soma deles foi {soma}')