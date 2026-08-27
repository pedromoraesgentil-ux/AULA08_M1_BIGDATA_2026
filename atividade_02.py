#LISTA, DISCIONARIO, FOR 
livros=[]

qtd= int(input('Quantos livros:'))

for i in range(qtd):
    print(f'\nLivro{i+1}')
    Livro={}

    Livro['Titulo'] = input('Titulo do livro:')
    Livro['Autor'] = input('Autor:')
    Livro['ano'] = int(input('Ano de publicação:'))
    Livro['Genero'] =input('Genero:')
    Livro['Paginas'] =int(input('Paginas:'))
    print(30*'=')

    livros.append(Livro) #adiciona na lista
    #print(livro)

    print('\n ----------Livros a partir de 2020 -----')

    for elemento in livros:
        if elemento ['ano'] >=2020:
            print(elemento ['Titulo'])
            print(elemento ['ano'])


    





