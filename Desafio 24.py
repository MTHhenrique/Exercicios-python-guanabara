# Crie um programa que leia o nome de uma cidade diga se ela começa ou não com o nome “SANTO”.

cidade = input('Digite o nome da cidade: ').strip().upper()
cidade = cidade.split()
santo = 'SANTO' in cidade[0]

if santo:
    print('O nome da cidade começa com Santo')

else:
    print('O nome da cidade não começa com Santo')