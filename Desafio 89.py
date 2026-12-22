# Crie um programa que leia nome e duas notas de vários alunos e guarde tudo em uma lista composta. No final, mostre um boletim contendo a média de cada um e permita que o usuário possa mostrar as notas de cada aluno individualmente.

# Fiz algumas alterações por diversão

alunos = []

while True:

    #menu
    print('SEJA BEM VINDO AO SISTEMA DA ESCOLA')
    print('')
    print('Funções do sistema:')
    print('A) Adicionar notas dos alunos')
    print('B) Editar notas dos alunos')
    print('C) Verificar notas dos alunos')
    print('D) Encerrar sistema')
    funcao = input('O que deseja fazer? ').upper()

    if funcao == 'A':
        nome = input('Digite o nome do aluno: ')
        n1 = float(input('Digite a primeira nota: '))
        n2 = float(input('Digite a segunda nota: '))
        n3 = float(input('Digite a terceira nota: '))
        n4 = float(input('Digite a quarta nota: '))
        media = (n1 + n2 + n3 + n4) / 4
        alunos.append([nome, n1, n2, n3, n4, media])
        print('Aluno cadastrado!')

    elif funcao == 'B':
        for i in range(len(alunos)):
            print(i, '-', alunos[i][0])

        num = int(input('Digite o número do aluno: '))

        if num >= 0 and num < len(alunos):
            qual = int(input('Qual nota deseja editar (1 a 4)? '))

            if qual >= 1 and qual <= 4:
                alunos[num][qual] = float(input('Digite a nova nota: '))
                soma = alunos[num][1] + alunos[num][2] + alunos[num][3] + alunos[num][4]
                alunos[num][5] = soma / 4
                print('Nota atualizada!')
            else:
                print('Nota inválida')
        else:
            print('Aluno não encontrado')

    elif funcao == 'C':
        print('----- BOLETIM -----')
        for i in range(len(alunos)):
            print(i, '-', alunos[i][0], '- Média:', alunos[i][5])

        num = int(input('Digite o número do aluno: '))

        if num >= 0 and num < len(alunos):
            print('-------------------')
            print('Aluno:', alunos[num][0])
            print('1ª nota:', alunos[num][1])
            print('2ª nota:', alunos[num][2])
            print('3ª nota:', alunos[num][3])
            print('4ª nota:', alunos[num][4])
            print('Média:', alunos[num][5])
            print('-------------------')
        else:
            print('Aluno não encontrado')

    elif funcao == 'D':
        print('Encerrando sistema...')
        break

    else:
        print('Opção inválida!!')