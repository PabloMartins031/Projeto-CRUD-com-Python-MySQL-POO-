# Projeto-CRUD-com-Python-MySQL-POO-
📌 Descrição
Este projeto é um sistema CRUD (Create, Read, Update, Delete) desenvolvido em Python utilizando MySQL como banco de dados.

O sistema aplica o padrão DAO (Data Access Object), separando responsabilidade entre camadas e organizando o código de forma estruturada, semelhante a projetos reais de backend.

---

# 🎯 Objetivo

Praticar:

- Conexão com banco de dados MySQL
- Organização em camadas
- Orientação a Objetos
- Separação de responsabilidades
- Estrutura profissional de backend
- Manipulação de dados via terminal

---

# 🏗 Estrutura do Projeto

Projeto/
│
├── Main.py
├── Database.py
├── models/
│   └── User.py
└── Dao/
    └── User_dao.py

---

# 📂 Responsabilidade de Cada Arquivo

## 🔹 Main.py
Camada de controle e interação com o usuário.

Responsável por:
- Receber dados via input
- Chamar métodos do DAO
- Exibir resultados no terminal
- Controlar o fluxo do sistema (menu)

---

## 🔹 Database.py
Responsável por:
- Criar e retornar a conexão com o MySQL
- Centralizar configurações de host, usuário, senha e banco

Exemplo:


import mysql.connector

def create_connect():
return mysql.connector.connect(
host="127.0.0.1",
user="root",
password="sua_senha",
database="customers"
)


---

## 🔹 models/User.py
Define a estrutura do objeto User.

Representa um registro da tabela `users`.

Exemplo:


class User:
def init(self, id=None, name=None, email=None):
self.id = id
self.name = name
self.email = email


---

## 🔹 Dao/User_dao.py
Camada responsável por executar comandos SQL.

Métodos implementados:

- save() → CREATE
- view() → READ (listar todos)
- find_by_id() → READ por ID
- update() → UPDATE
- delete() → DELETE

---

# 🗄 Banco de Dados

Banco utilizado:

customers

Tabela:

users

Estrutura da tabela:


CREATE TABLE users (
id INT AUTO_INCREMENT PRIMARY KEY,
name VARCHAR(100),
email VARCHAR(100)
);


---

# ⚙️ Funcionalidades Implementadas

## ✅ Criar usuário
Insere um novo registro no banco de dados.

## ✅ Listar usuários
Retorna todos os usuários cadastrados.

## ✅ Buscar usuário por ID
Retorna um usuário específico.

## ✅ Atualizar usuário
Atualiza nome e email de um usuário pelo ID.

## ✅ Deletar usuário
Remove um registro do banco pelo ID.

---

# 🔄 Fluxo do Sistema

1. Usuário escolhe uma opção no menu.
2. Main.py recebe o input.
3. O método correspondente do UserDao é chamado.
4. O DAO executa o comando SQL.
5. O resultado retorna ao Main.py.
6. A informação é exibida no terminal.

---

# 🧠 Conceitos Aplicados

- CRUD
- DAO Pattern
- Separação de camadas
- Orientação a Objetos
- Conexão com banco relacional
- Uso de cursor.rowcount para validar operações
- Organização modular de projeto

---

# 🚀 Como Executar

1️⃣ Instale a dependência:

pip install mysql-connector-python

2️⃣ Configure o banco de dados no arquivo Database.py.

3️⃣ Execute o sistema:

python Main.py

---

# 📈 Possíveis Melhorias Futuras

- Implementar tratamento de exceções (try/except)
- Usar context manager (with) para gerenciar conexão
- Criar camada Service
- Transformar em API REST com Flask ou FastAPI
- Implementar autenticação
- Criar testes automatizados
- Usar variáveis de ambiente (.env)

---

# 👨‍💻 Autor

Pablo Martins

---

# 📌 Finalidade

Projeto com finalidade educacional para consolidação de fundamentos de backend com Python e banco de dados relacional.
