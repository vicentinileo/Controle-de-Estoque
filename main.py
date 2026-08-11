from funcoes import *
from time import sleep
from funcoes import fornecedores



#sleep(0.5)
while True:

    print("=== SISTEMA DE ESTOQUE ===")
    #sleep(1)
    menu(['Cadastrar produto',
        'Listar produtos',
        'Atualizar produto',
        'Excluir produto',
        'Mostrar Histórico',
        'Sair'])

    #sleep(0.5)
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
            categoria = input('Categoria: ').lower()

            fornecedor = listar_fornecedores()

            print("Fornecedores disponíveis:")

            for id_fornecedor, loja in fornecedor:
                print(f"{id_fornecedor} - {loja}    ")
            
            id_fornecedor = input ('Id do fornecedor: ')
            
            cadastro = cadastrar_produto(nome,quantidade,preco,categoria,id_fornecedor)

            if cadastro["status"]:
                print(f"{cadastro['nome']} foi adicionado com sucesso! Seu ID é {cadastro['id_produto']}")

            else:
                print(f'{cadastro['erro']}')


        if alternativa['opcao'] == 2:

           # sleep(0.5)
            print("carregando")

            print('Digite 0 se quiser listar todos.')

            num = any_opcao(input('Id_produto: '))

            if num['status']:

                produto = listar_produto(num['valor'])

                if not produto['status']:

                    if produto['erro'] == 'vazio':

                        print("Não há resultados para essa busca.")

                    else:

                        print(f"{produto['erro']}")

                else:

                    print(f"{produto['produto\n']}")

            else:
                print(f'{num['error']}')


        if alternativa['opcao'] == 3:
            id_produto = any_opcao(input('Id_produto: '))
            if not id_produto['status']:
                print('Id inválido')
                continue
            id_produto = id_produto['valor']


            print("Digite os novos valores")

            nome = input('Nome: ')

            quantidade = any_opcao(input('Quantidade: '))

            if not quantidade['status']:
                print('Digite um valor válido')
                continue
            quantidade = quantidade['valor']
            dinheiro = preco(input('Preco: '))

            if not dinheiro:
                print("Preço inválido")
                continue

            dinheiro= dinheiro['preco']
            categoria = input('Categoria: ')

            update = atualizar_produto(id_produto,nome,quantidade,dinheiro,categoria)

            print("Atualizado com sucesso!")


        if alternativa['opcao'] == 4:

            id_produto = any_opcao(input('Id -> '))
            if not id_produto['status']:
                print('Produto não encontrado.')

                continue
            id_produto = id_produto['valor']
            apagar = remover_produto(id_produto)

            if not apagar['status']:
                print('Produto não existe.')

            else:
                print('Produto apagado com sucesso!')


        if alternativa['opcao'] == 5: 

            mostrar = historico()
            print(mostrar)
        if alternativa['opcao']:
            break