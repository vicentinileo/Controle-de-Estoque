import sqlite3


#menu
def menu(lista):
    for i in range(len(lista)):
        print(f"{i+1} - {lista[i]}")

#Funcoes de validação
def opcao(op):
    try:

        numero_opcao = int(op)
        if 0 < numero_opcao <=13:
             
             return {
                        "status": True,
                        "opcao": numero_opcao
                    }

        
        return {
                    "status": False,
                    "opcao": None
                }

    
    except ValueError:
        return {
                    "status": False,
                  "opcao": None
                }   






#Funcionalidades produtos
def cadastrar_produto(nome,quantidade,preco_unitario,id_fornecedor):
        
        try:
            conexao = sqlite3.connect('estoque.db')
            cursor = conexao.cursor()

            cursor.execute ( 
            """ 
            INSERT INTO Produto
            (nome,quantidade,preco_unitario,id_fornecedor)
            VALUES
            (?,?,?,?)
            """,
            (nome,quantidade,preco_unitario,id_fornecedor)

            )

            conexao.commit()
            id_produto = cursor.lastrowid
            conexao.close()

            return {
                 
                 "status": True,
                 "id_produto": id_produto
            }

        except sqlite3.Error:
             
             return {
                "status": False,
                "id_produto": None
                  
             } 



