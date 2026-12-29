# dicionarios sao uma colecao nao ordenada de elementos, que sao armazenados em pares de chave e valor.
# serve para programas que precisam armazenar dados de forma estruturada, como por exemplo, um cadastro de usuarios.

dicionario = {'nome': 'João', 'idade': 25, 'cidade': 'São Paulo'} # dicionario nao ordenado
              #chave  #valor

dicionario_com_listas = {'livros': ['O Senhor dos Anéis', 'Harry Potter', 'O Hobbit'], 'filmes': ['O Poderoso Chefão', 'star wars']} # dicionario com listas como valores

print("nome :", dicionario['nome']) # acessando o valor da chave 'nome'
print("idade :", dicionario['idade']) # acessando o valor da chave 'idade'
print("cidade :", dicionario['cidade']) # acessando o valor da chave 'cidade'

print("livros :", dicionario_com_listas['livros']) # acessando o valor da chave 'livros'
print("filmes :", dicionario_com_listas['filmes']) # acessando o valor da chave 'filmes'