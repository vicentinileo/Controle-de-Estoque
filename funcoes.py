import sqlite3
from time import sleep

#Funcionalidade fornecedor

fornecedores = [{
        "nome": "Tech Distribuidora",
        "cnpj": "12345678000190",
        "telefone": "21987654321",
        "email": "contato@techdistribuidora.com",
        "uf": "RJ"
    },
    {
        "nome": "Eletronica Brasil",
        "cnpj": "23456789000181",
        "telefone": "11976543210",
        "email": "contato@eletronicabrasil.com",
        "uf": "SP"
    },
    {
        "nome": "Mega Componentes",
        "cnpj": "34567890000172",
        "telefone": "31965432109",
        "email": "vendas@megacomponentes.com",
        "uf": "MG"
    },
    {
        "nome": "Sul Tecnologia",
        "cnpj": "45678901000163",
        "telefone": "51954321098",
        "email": "contato@sultecnologia.com",
        "uf": "RS"
    },
    {
        "nome": "Norte Eletronica",
        "cnpj": "56789012000154",
        "telefone": "91943210987",
        "email": "vendas@norteeletronica.com",
        "uf": "PA"
    },
    {
        "nome": "Centro Tech",
        "cnpj": "67890123000145",
        "telefone": "61932109876",
        "email": "contato@centrotech.com",
        "uf": "DF"
    },
    {
        "nome": "Bahia Componentes",
        "cnpj": "78901234000136",
        "telefone": "71921098765",
        "email": "vendas@bahiacomponentes.com",
        "uf": "BA"
    },
    {
        "nome": "Parana Informatica",
        "cnpj": "89012345000127",
        "telefone": "41910987654",
        "email": "contato@paranainformatica.com",
        "uf": "PR"
        
    }]
        
def cadastro_fornecedor(fornecedores):

    conexao = sqlite3.connect('estoque.db')
    cursor = conexao.cursor()

    cursor.executemany(

        """

        INSERT INTO Fornecedor
        (nome,cnpj,telefone,email,uf)
        VALUES
        (?,?,?,?,?)

        """, (

              ( fornecedor['nome'],
                fornecedor['cnpj'],
                fornecedor['telefone'],
                fornecedor['email'],
                fornecedor['uf'] )

                for fornecedor in fornecedores

    )   
    )

    conexao.commit()
    conexao.close()

def listar_fornecedores():
    conexao = sqlite3.connect('estoque.db')
    cursor = conexao.cursor()

    cursor.execute("""
        SELECT id_fornecedor, nome
        FROM Fornecedor
        ORDER BY id_fornecedor
    """)

    fornecedores = cursor.fetchall()

    conexao.close()

    return fornecedores



#menu
def menu(lista):
    for i in range(len(lista)):
        sleep(0.5)
        print(f"{i+1} - {lista[i]}")
        sleep(0.1)

#Funcoes de validação
def opcao(op):
    try:

        numero_opcao = int(op)
        if 0 < numero_opcao <=8:
             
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
def any_opcao(op):


    try:
        nova = int(op)

    except ValueError as error:

        return {
            "status": False,
            "erro": str(error)
        }
    else:
        return {
            "status": True,
            "valor": nova
        }
def preco(valor):
    try:
        novo = float(valor)
    except ValueError as erro:
        return{
            "status":False,
            "erro": str(erro)
        }
    else:
        return {
            "status": True,
            "preco": novo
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

            id_produto = cursor.lastrowid

            cursor.execute(
                """
                INSERT INTO Historico_movimentacao
                    (quantidade,id_produto,tipo_movimentacao)
                VALUES (?,?,?)
                """, (quantidade,id_produto,'ENTRADA')




            )
            conexao.commit()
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

        if id_produto != 0:

            cursor.execute(

                """
                SELECT * FROM Produto
                where id_produto = ?
                """,
                (id_produto,)
            )

            resultado = cursor.fetchone()
            conexao.close()

            if resultado:

                return {

                    "status": True,
                    "produto": resultado,
                    
                    }

            return {

                "status":False,
                "erro": 'vazio'

                }
        else:

            conexao = sqlite3.connect('estoque.db')
            cursor = conexao.cursor()

            cursor.execute (

                """ 
                SELECT * FROM Produto

                """
            )

            resultado = cursor.fetchall()
            conexao.close()

            if resultado:

                return {

                    "status": True,
                    "produto": resultado

                    }

            else:

                return {

                    "status": False,
                    "erro": 'vazio'
                    
                    }
            
     except sqlite3.Error as erro:

        return {

            "status": False,
            "erro": str(erro)

            }

def atualizar_produto(id_produto,nome,quantidade,preco,categoria):
    conexao = sqlite3.connect('estoque.db')
    cursor = conexao.cursor ()

    cursor.execute (     """
        UPDATE Produto
        SET nome = ?,
            quantidade = ?,
            preco_unitario = ?,
            categoria = ?

        WHERE id_produto = ?
        """, (nome,quantidade['valor'],preco,categoria,id_produto)

    )

    conexao.commit()
    conexao.close()
    return {
        "status": True

    }

def remover_produto(id_produto):
    conexao = sqlite3.connect('estoque.db')
    cursor = conexao.cursor()

    cursor.execute("""
        DELETE FROM Produto
        WHERE id_produto = ?
    """, (id_produto,))

    if cursor.rowcount == 0:
        conexao.close()

        return {
            "status": False,
            "erro": "vazio"
        }



    conexao.commit()
    conexao.close()

    return {
        "status": True
    } 


#historico de movimentacao

def historico():
    conexao = sqlite3.connect('estoque.db')
    cursor = conexao.cursor()

    cursor.execute(

        """
        SELECT * 
        FROM Historico_movimentacao

        """ 
        

        ) 
    resultado = cursor.fetchall()
    conexao.close()
    return resultado