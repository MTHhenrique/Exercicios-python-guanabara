# Faça um programa que leia uma frase pelo teclado e mostre quantas vezes aparece a letra “A”, em que posição ela aparece a primeira vez e em que posição ela aparece a última vez.

frase = input('Digite uma frase: ').strip().upper()

contagem = frase.count('A')
primeira = frase.find('A') + 1
ultima = frase.rfind('A') + 1

print(f'A letra A aparece {contagem} vezes.')
print(f'A primeira letra A aparece na posição {primeira}.')
print(f'A última letra A aparece na posição {ultima}.')