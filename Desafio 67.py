# Faça um programa que mostre a tabuada de vários números, um de cada vez, para cada valor digitado pelo usuário. O programa será interrompido quando o número solicitado for negativo. 
digitado = 0

while True: 
    digitado = float(input('Digite um número: '))
    contagem = 0

    if 0 <= digitado:
        while contagem < 10:
            contagem += 1
            soma = digitado * contagem
            print(f'{digitado} x {contagem} = {soma}')

    else:
        break