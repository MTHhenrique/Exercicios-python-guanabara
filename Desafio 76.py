# Crie um programa que tenha uma tupla única com nomes de produtos e seus respectivos preços, na sequência. 
# No final, mostre uma listagem de preços, organizando os dados em forma tabular.

produtos = ('Lápis', 1.75,
            'Borracha', 2.00,
            'Caderno', 15.90,
            'Mochila', 120.00)

print('-' * 30)
print(f'{"LISTAGEM DE PREÇOS":^30}')
print('-' * 30)

for pos in range(0, len(produtos), 2):
    print(f'{produtos[pos]:.<20} R$ {produtos[pos+1]:>7.2f}')

print('-' * 30)