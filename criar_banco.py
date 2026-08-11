import sqlite3




conexao = sqlite3.connect('estoque.db')
cursor = conexao.cursor()

cursor.execute(

""" 
CREATE TABLE Fornecedor (
    id_fornecedor INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    cnpj TEXT NOT NULL UNIQUE,
    telefone TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    uf TEXT NOT NULL CHECK(LENGTH(uf) = 2),
    data_cadastro TEXT DEFAULT CURRENT_TIMESTAMP NOT NULL
)STRICT;

"""

)


cursor.execute (

"""
CREATE TABLE Produto (
    id_produto INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    quantidade INTEGER NOT NULL CHECK(quantidade >= 0),
    preco_unitario REAL NOT NULL CHECK(preco_unitario >= 0),
    data_cadastro  TEXT DEFAULT CURRENT_TIMESTAMP NOT NULL,
    categoria TEXT NOT NULL,
    id_fornecedor INTEGER NOT NULL,

    FOREIGN KEY (id_fornecedor) REFERENCES  Fornecedor (id_fornecedor)

)STRICT

"""
)

cursor.execute (

""" 
CREATE TABLE Historico_movimentacao (
    id_movimentacao INTEGER PRIMARY KEY AUTOINCREMENT,
    data_movimentacao  TEXT DEFAULT CURRENT_TIMESTAMP NOT NULL,
    quantidade INTEGER NOT NULL CHECK(quantidade >0),
    id_produto INTEGER NOT NULL,
    tipo_movimentacao TEXT NOT NULL CHECK(tipo_movimentacao in ('ENTRADA','SAIDA')),
    FOREIGN KEY (id_produto) REFERENCES Produto (id_produto)
)STRICT

"""
)

conexao.commit()
conexao.close()


