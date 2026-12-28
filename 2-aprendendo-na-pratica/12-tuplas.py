# a tupla é uma estrutura de dados que armazena uma coleção de elementos, que podem ser de tipos diferentes. Diferente das listas, as tuplas são imutáveis, ou seja, uma vez criadas, seus elementos não podem ser alterados.

# declarando uma tupla
minha_tupla = (1, 2, 3, 4, 5) # a diferença entre listas e tuplas é que as listas são declaradas com colchetes [] e as tuplas são declaradas com parênteses ().

print(minha_tupla) # exibindo a tupla completa  

contagem = minha_tupla.count(2) # o método count() retorna o número de vezes que um elemento aparece na tupla.
print(f"quantidade de vezes que o elemento 2 aparece na tupla: {contagem}") # exibindo a contagem do elemento 2 na tupla

indice = minha_tupla.index(3) # o método index() retorna o índice do primeiro elemento encontrado na tupla.
print(f"índice do elemento 3 na tupla: {indice}") # exibindo o índice do elemento 3 na tupla
