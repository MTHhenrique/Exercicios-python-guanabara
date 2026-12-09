# Crie uma tupla preenchida com os 20 primeiros colocados da Tabela do Campeonato Brasileiro de Futebol, na ordem de colocação. Depois mostre:
# a) Os 5 primeiros times.     b) Os últimos 4 colocados.     c) Times em ordem alfabética.     d) Em que posição está o time da Chapecoense.

# Vou fazer umas alterações por diversão 

selecoes = ('Estados Unidos', 'Itália', 'Brasil', 'Turquia', 'Canadá', 'Japão', 'Países Baixos', 'Polônia', 'China', 'República Checa', 'Sérvia', 'Alemanha', 'Bélgica', 'Tailândia', 'República Dominicana', 'Ucrânia', 'França', 'Bulgária')

print('--------------- COLOCAÇÕES DA TABELA DAS SELEÇÕES FEMININAS DE VÔLEI (09/12/2026) ----------------')

print('Seleções em ordem alfabetica:', sorted(selecoes))


print('As 5 primeiras colocadas:', selecoes[0:5])


print('As 4 últimas colocadas:', selecoes[14:])


print('Posição Brasileira:', selecoes.index('Brasil') + 1)