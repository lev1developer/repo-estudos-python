# if é para se, elif se for, else é para nenhum dos dois


# exemplo de if

idade = 18
print('exemplo de condicional if, e comparadores')

# tipos de operadores de comparação: >, <, >=, <=, ==, !=

if idade >= 18: # se for maior ou igual a 18
    print('Maior de idade')

if idade == 18: # se for igual a 18, caso ao contrário não vai executar
    print('Tem 18 anos')

if idade <= 18: # se for menor ou igual a 18
    print('Menor de idade')

if idade != 18: # se for diferente de 18, apenas vai executar se for diferente
    print('Não tem 18 anos')

# comandos elif e else

print('exemplo de condicional if, elif e else')

if idade >= 18:
    print('Maior de idade') # se tiver 18, maior de idade, vai executar esse comando   
elif idade >= 12:
    print('Tem é um adolescente') #se tiver entre 12 e 18, vai rodar esse comando
else:
    print('Menor de idade') # se for menor que 12 anos, vai rodar esse comando

mensagem = 'pode habilitar' if idade >= 17 else 'nao pode habilitar' # operador ternário
print(mensagem)