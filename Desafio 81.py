# Crie um programa que vai ler vários números e colocar em uma lista. Depois disso, mostre:     A) Quantos números foram digitados.                                                                                   
# B) A lista de valores, ordenada de forma decrescente.         C) Se o valor 5 foi digitado e está ou não na lista.

lista = []

while True:
    novo = float(input('Digite um número: '))
    lista.append(novo)

    while True:
            escolha = input('Deseja continuar [Y/N]? ').strip().upper()
    
            if escolha == 'Y':
                print('Continuando...')
                break
            elif escolha == 'N':
                print('Encerrando...')
                break
            else:
                print('Resposta inválida! Digite Y ou N.')
    
    if escolha == 'N':
        break

print(f'Foram digitados {len(lista)} números')
lista.sort(reverse=True)
print('Os valores digitados foram: ', lista)

if 5 in lista:
    print('Existe o número 5 na lista')
else:
    print('Não existe o número 5 na lista')