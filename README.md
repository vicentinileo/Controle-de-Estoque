# 📦 Sistema de Controle de Estoque

Sistema de Controle de Estoque desenvolvido em **Python**, utilizando **SQLite** como banco de dados.

O projeto foi desenvolvido com o objetivo de praticar conceitos de programação em Python, manipulação de banco de dados e integração entre uma aplicação e um banco de dados relacional.

---

## 🎯 Objetivo

O sistema tem como objetivo facilitar o gerenciamento de produtos de um estoque, permitindo realizar operações de cadastro, consulta, atualização e exclusão de produtos.

O projeto também possui um histórico de movimentações para auxiliar no acompanhamento das alterações realizadas no estoque.

---

## 🛠️ Tecnologias utilizadas

- 🐍 **Python**
- 🗄️ **SQLite**
- 🔗 **SQL**

---

## ⚙️ Funcionalidades

O sistema permite:

- ➕ Cadastrar produtos
- 🔎 Consultar produtos
- ✏️ Atualizar informações de produtos
- 🗑️ Excluir produtos
- 📋 Visualizar produtos cadastrados
- 📊 Acompanhar informações do estoque
- 📝 Registrar e consultar o histórico de movimentações
- 💾 Armazenar os dados utilizando SQLite

---

## 🗄️ Banco de Dados

O projeto utiliza o **SQLite** para armazenamento dos dados.

O SQLite é um banco de dados relacional leve, integrado à aplicação e adequado para projetos que não necessitam de um servidor de banco de dados separado.

Durante o desenvolvimento foram utilizados conceitos como:

- Tabelas
- Chaves primárias
- SQL
- `INSERT`
- `SELECT`
- `UPDATE`
- `DELETE`
- Consultas SQL
- Conexão entre Python e SQLite
- CRUD

---

## 📂 Estrutura do projeto

```text
Sistema-Controle-Estoque/
│
├── 📄 main.py          # Arquivo principal da aplicação
├── 📄 funcoes.py       # Funções utilizadas pelo sistema
├── 🗄️ estoque.db       # Banco de dados SQLite
├── 📄 README.md        # Documentação do projeto
└── 📄 .gitignore       # Arquivos ignorados pelo Git