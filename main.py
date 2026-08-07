from funcoes import *
while True:
    menu(['Cadastrar produto',
        'Listar produtos',
        'Consultar produto',
    ' Atualizar produto',
        'Excluir produto',

        'Cadastrar fornecedor',
        'Listar fornecedores',
        'Consultar fornecedor',
        'Atualizar fornecedor',
        'Excluir fornecedor',

        'Consultar histórico de movimentações',
        'Consultar produtos com estoque baixo',
        'Sair'])


    alternativa = opcao (input('Escolha -> '))

    if not alternativa["status"]:

        if alternativa["erro"].lower() == 'numero-errado':
            print(f'Por favor, selecione uma alternativa válida')

        elif alternativa['erro'].lower() == 'nao-numero':
            print(f'Sua escolha precisa ser um número.')


    else:
        

        if alternativa['opcao'] == 1:

            nome = input('Nome:')
            quantidade = input('Quantidade: ')
            preco = input ('Preço: ')
            categoria = input('Categoria: ')
            print ('1 - Samsung \n' \
                  '2 - Logitech \n'
                  '3 - Redragon')
            
            id_fornecedor = input ('Id do fornecedor: ')
            
            cadastro = cadastrar_produto(nome,quantidade,preco,categoria,id_fornecedor)

            if cadastro["status"]:
                print(f"{cadastro['nome']} foi adicionado com sucesso! Seu ID é {cadastro['id_produto']}")

            else:
                print(f'{cadastro['erro']}')


                