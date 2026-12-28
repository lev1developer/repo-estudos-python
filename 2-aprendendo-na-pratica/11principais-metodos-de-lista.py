#declarando uma lista
minha_lista = [1, 2, 3, "sim", 4, 5, True, False]

#alterando elementos da lista
minha_lista = [1, 2, 3, "sim", 4, 5, True, False] #minhas lista antes de ser alterada
minha_lista[0] = "elemento_alterado" #alterando o primeiro elemento da lista
print("minha lista alterada:", minha_lista)

#append() - adiciona um elemento ao final da lista
minha_lista.append("novo_elemento_no_final") #adicionando um novo elemento ao final da lista
print("minha lista com novo elemento:", minha_lista)

#index() - retorna o índice do elemento especificado
indice = minha_lista.index("sim") #retorna o índice do elemento "sim" na lista
print("índice do elemento 'sim':", indice)

#insert() - insere um elemento em uma posição específica da lista
minha_lista.insert(2, "newindice2") #inserindo um novo elemento no índice 2 da lista
print("minha lista com novo elemento no índice 2:", minha_lista)

#pop() - remove e retorna o último elemento da lista
elemento_removido = minha_lista.pop(0) #removendo o último elemento da lista
print("elemento removido:", elemento_removido)
print("minha lista após remover o elemento:", minha_lista)

#remove() - remove o primeiro elemento da lista que corresponde ao valor especificado
minha_lista.remove(5) #removendo o elemento 5 da lista
print("minha lista após remover o elemento 5:", minha_lista)

#sort() - ordena os elementos da lista em ordem crescente, mas somente se todos os elementos forem do mesmo tipo de dado
minha_lista_sort_num = [3, 1, 4, 2, 5] #lista com elementos do mesmo tipo de dado
minha_lista_sort_num.sort() #ordenando a lista em ordem crescente
print("minha lista ordenada:", minha_lista_sort_num)

minha_lista_sort_str = ["banana", "abacaxi", "laranja", "uva"] #lista com elementos do mesmo tipo de dado
minha_lista_sort_str.sort() #ordenando a lista em ordem crescente
print("minha lista ordenada:", minha_lista_sort_str)