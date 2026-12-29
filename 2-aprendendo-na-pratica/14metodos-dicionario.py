# criando um dicionario
pessoa = {'nome': 'Maria', 'idade': 30, 'cidade': 'sao paulo'}

# acessando os valores do dicionario
print("Nome:", pessoa['nome']) # acessando o valor da chave 'nome'
print("Idade:", pessoa['idade']) # acessando o valor da chave 'idade'
print("Cidade:", pessoa['cidade']) # acessando o valor da chave 'cidade'

# adicionando um novo par chave-valor ao dicionario
pessoa['sobrenome'] = 'Silva' 
print("Sobrenome:", pessoa['sobrenome']) # acessando o valor da chave 'sobrenome'

# modificando um valor existente no dicionario
pessoa['idade'] = 31
print("Idade atualizada:", pessoa['idade']) # acessando o valor da chave 'idade' apos a atualizacao

# removendo um par chave-valor do dicionario
del pessoa['cidade'] # removendo o par chave-valor com a chave 'cidade'
print("Dicionario apos remover a chave 'cidade':", pessoa) # exibindo o dicionario apos a remocao da chave 'cidade'

# keys() - retorna uma lista com todas as chaves do dicionario

# caso queira acessar uma chave especifica do dicionario, podemos converter as chaves em uma lista e acessar pelo indice
pessoas = list(pessoa.keys()) # convertendo as chaves do dicionario em uma lista
print("Chaves do dicionario:", pessoa) # exibindo todas as chaves
print("primeira chave do dicionario:", pessoas [0]) # exibindo todas as chaves como lista

# values() - retorna uma lista com todos os valores do dicionario
valores = list(pessoa.values()) # convertendo os valores do dicionario em uma lista
print("Valores do dicionario:", pessoa) # exibindo todos os valores
print("quarto valor do dicionario:", valores[1]) # exibindo o segundo valor do dicionario como lista


# items() - retorna uma lista de tuplas, onde cada tupla é um par chave-valor do dicionario
itens = list(pessoa.items()) # convertendo os itens do dicionario em uma lista de tuplas
print("Itens do dicionario:", itens) # exibindo todos os itens do dicionario
print("primeiro e segundo item do dicionario:", itens[0][1]) # exibindo o primeiro e o segundo item do dicionario como lista de tuplas