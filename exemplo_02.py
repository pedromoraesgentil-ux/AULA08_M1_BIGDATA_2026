pessoa = {}

#print(pessoa)

pessoa['nome'] = input(f'Informe o nome:')
pessoa['ano_nascimento'] = int(input(f'Informe o ano de nascimento '))
idade=2026- pessoa['ano_nascimento']
print(pessoa)
print(f'A idade é {idade}')


