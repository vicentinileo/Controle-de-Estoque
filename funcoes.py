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
                    "opcao": None,
                    "erro": 'numero-errado'
                }

    
    except ValueError:
        return {
                    "status": False,
                    "opcao": None,
                    "erro":'nao-numero'
                }   



#Funcionalidades produtos
def cadastrar_produto(nome,quantidade,preco_unitario,categoria,id_fornecedor):
        
        
        try:
            conexao = sqlite3.connect('estoque.db')
            cursor = conexao.cursor()

            cursor.execute ( 
            """ 
            INSERT INTO Produto
            (nome,quantidade,preco_unitario,categoria,id_fornecedor)
            VALUES
            (?,?,?,?,?)
            """,
            (nome,quantidade,preco_unitario,categoria,id_fornecedor)

            )

            conexao.commit()
            id_produto = cursor.lastrowid
            conexao.close()

            return {
                 
                 "status": True,
                 "id_produto": id_produto,
                 "nome": nome
            }

        except sqlite3.Error as erro:
             
             return {
                "status": False,
                "erro": erro
                  
             } 


def listar_produto(id_produto):
     
     try:

        conexao = sqlite3.connect('estoque.db')
        cursor = conexao.cursor()

        cursor.execute(

            """
            SELECT * FROM Produto
            where id = ?
            """,
            (id_produto,)
        )

        resultado = cursor.fetchone()
        conexao.close

        if resultado:
            return {
                "status": True,
                "produto": resultado,
                
                }

        return {
            "status":False,
            "erro": 'vazio'
            }
     
     except sqlite3.error as erro:

        return {

            "status": False,
            "erro": str(erro)
            }


    
