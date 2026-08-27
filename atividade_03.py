#Quais vendedores atingiram a meta mensal 

# 3 vendedores - NOME, REGIÃO, VALOR TOTAL DE VENDAS E QUANTIDADE DE VENDAS 

#VENDEDORES QUE BATERAM A META DE r$5000.000

vendedores=[]

for i in range(3):
    cadastro= {}
    
    cadastro ['nome'] =input('Nome do vendedor:')
    cadastro ['região'] =input('Região de atuação:')
    cadastro ['vendas'] =int(input('Informe o valor das vendas'))
    cadastro ['quantidade'] =int(input('Informe a quantidade de vendas'))
    print(30*'=')

    vendedores.append(cadastro)

for elemento in vendedores: 
    if elemento ['vendas'] >=5000:
        print(f'Vendedor:{elemento['nome']}| META BATIDA!!')

