# Crie um programa que leia a idade e o sexo de várias pessoas. A cada pessoa cadastrada, o programa deverá perguntar se o usuário quer ou não continuar. No final, mostre:
# A) quantas pessoas tem mais de 18 anos.      B) quantos homens foram cadastrados.      C) quantas mulheres tem menos de 20 anos. 
mulher = 0
homem = 0
maior = 0

while True:
    idade = int(input('Digite a idade: '))
    genero = input('Qual é o gênero[M/F]? ').strip().upper()

    if idade > 18:
        maior += 1

    if genero == 'M':
        homem += 1

    if genero == 'F' and idade < 20:
        mulher += 1

    escolha = input('Deseja continuar[S/N]? ').strip().upper()

    if escolha == 'S':
        print('Continuando...')

    else:
        print(f'Pessoas com mais de 18 anos: {maior}')
        print(f'Homens cadastrados: {homem}')
        print(f'Mulheres com menos de 20 anos: {mulher}')
        break