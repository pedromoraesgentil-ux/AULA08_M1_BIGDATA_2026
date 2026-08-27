#lista = [0['a','b','c'],2,3]

produto = {
    
    'nome': 'Notebook',
    'preco': 3500,
    'marca': 'Lenovo'
}

print(f'Marca do produto: {produto["marca"]}')
print(f'Dicionário inicial: {produto}')

print('\nAlterando o Dicionário' )
produto['marca']='HP'#Alterando o valor de uma chave 

produto['tela']= '17'#Criar uma chave

del produto ['preco'] #apaga a chave do preco 



print(produto)





