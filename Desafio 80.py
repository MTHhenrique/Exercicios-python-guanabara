# Crie um programa onde o usuário possa digitar cinco valores numéricos e cadastre-os em uma lista, já na posição correta de inserção (sem usar o sort()).
# No final, mostre a lista ordenada na tela.

lista = []

for c in range(5):
    novo = int(input('Digite um número: '))

    if c == 0 or novo > lista[-1]:
        lista.append(novo)
        print('Adicionado ao final da lista.')
    else:
        pos = 0

        while pos < len(lista):
            if novo <= lista[pos]:
                lista.insert(pos, novo)
                print(f'Adicionado na posição {pos}.')
                break
            pos += 1

print(f'Os valores em ordem crescente são: {lista}')