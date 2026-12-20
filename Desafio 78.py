# Faça um programa que leia 5 valores numéricos e guarde-os em uma lista. No final, mostre qual foi o maior e o menor valor digitado e as suas respectivas posições na lista.

lista = [float(input('Digite um número: ')),
        float(input('Digite um número: ')),
        float(input('Digite um número: ')),
        float(input('Digite um número: ')),
        float(input('Digite um número: '))]

print(f'O maior valor foi {max(lista)} e está na posição {lista.index(max(lista))}')
print(f'O menor valor foi {min(lista)} e está na posição {lista.index(min(lista))}')