# Crie um programa que tenha uma tupla com várias palavras (não usar acentos). Depois disso, você deve mostrar, para cada palavra, quais são as suas vogais

palavras = ('python', 'programacao', 'computador', 'livro')

contagem = 0
fim = len(palavras)

while palavras [contagem]:
    print(f'Contagem de vogais da palavra {palavras[contagem]}')
    vogais = palavras[contagem].count('a')
    print(f'A = {vogais}')
    vogais = palavras[contagem].count('e')
    print(f'E = {vogais}')
    vogais = palavras[contagem].count('i')
    print(f'I = {vogais}')
    vogais = palavras[contagem].count('o')
    print(f'O = {vogais}')
    vogais = palavras[contagem].count('u')
    print(f'U = {vogais}')

    contagem += 1

    if contagem == fim:
        break