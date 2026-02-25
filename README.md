# Projeto-CRUD-com-Python-MySQL-POO-
📌 Descrição

Este projeto implementa um CRUD básico utilizando:

Programação Orientada a Objetos (POO)

MySQL como banco de dados

mysql-connector-python para conexão

Arquitetura em camadas (Model + DAO + Main)

O objetivo é demonstrar como integrar classes Python com persistência em banco de dados relacional.

🛠 Tecnologias Utilizadas

Python 3.x

MySQL Server

mysql-connector-python

Ambiente virtual (venv)

⚙️ Instalação Passo a Passo
1️⃣ Instalar Python

Baixe e instale:

https://www.python.org/downloads/

Após instalar, verifique:

python --version

ou

py --version
2️⃣ Criar Ambiente Virtual

Dentro da pasta do projeto:

python -m venv .venv

Ativar o ambiente:

Windows:
.venv\Scripts\activate
Linux / Mac:
source .venv/bin/activate
3️⃣ Instalar Dependência
pip install mysql-connector-python

Verifique se instalou corretamente:

pip list
4️⃣ Instalar MySQL Server

Baixe:

https://dev.mysql.com/downloads/

Durante a instalação:

Defina usuário: root

Defina senha

Configure porta padrão: 3306

Após instalar, teste no terminal:

mysql -u root -p
🗄 Configuração do Banco de Dados

Dentro do MySQL, execute:

CREATE DATABASE customers;

USE customers;

CREATE TABLE customers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100)
);
📂 Estrutura do Projeto
Projeto/
│
├── Datebase.py
├── Main.py
│
├── Dao/
│   └── User_dao.py
│
└── models/
    └── User.py
📄 Explicação dos Arquivos
🔹 Datebase.py

Responsável por criar a conexão com o MySQL.

import mysql.connector

def create_connect():
    return mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="SUA_SENHA",
        port=3306,
        database="customers"
    )

Função:

Centraliza a conexão

Evita repetição de código

Facilita manutenção

🔹 models/User.py

Representa a entidade do sistema.

class User:
    def __init__(self, name, email, id=None):
        self.id = id
        self.name = name
        self.email = email

Função:

Representa um registro da tabela

Não possui SQL

Apenas modela os dados

🔹 Dao/User_dao.py

Responsável pelas operações no banco.

from Datebase import create_connect
from models.User import User

class UserDao:

    def save(self, user):
        connect = create_connect()
        cursor = connect.cursor()

        sql = "INSERT INTO customers (name, email) VALUES (%s, %s)"
        values = (user.name, user.email)

        cursor.execute(sql, values)
        connect.commit()

        cursor.close()
        connect.close()

    def view(self):
        connect = create_connect()
        cursor = connect.cursor()

        cursor.execute("SELECT id, name, email FROM customers")
        result = cursor.fetchall()

        users = []
        for line in result:
            user = User(name=line[1], email=line[2], id=line[0])
            users.append(user)

        cursor.close()
        connect.close()

        return users

Função:

Executar SQL

Inserir dados

Buscar dados

Converter registros do banco em objetos

🔹 Main.py

Responsável por executar o sistema.

from models.User import User
from Dao.User_dao import UserDao

dao = UserDao()

# Criar usuário
user = User(name="Pablo", email="pablo@gmail.com")
dao.save(user)

# Listar usuários
users = dao.view()

for u in users:
    print(u.id, u.name, u.email)

Função:

Criar objetos

Chamar métodos do DAO

Controlar fluxo da aplicação

▶️ Como Executar o Projeto

Ative o ambiente virtual

Certifique-se que o MySQL está rodando

Execute:

python Main.py

Se tudo estiver correto, os usuários cadastrados serão exibidos no terminal.

🧠 Conceitos Aplicados

Programação Orientada a Objetos

Separação de responsabilidades

Camada de acesso a dados (DAO)

Conexão com banco relacional

CRUD básico

🚀 Próximas Melhorias

Implementar update()

Implementar delete()

Adicionar tratamento de exceções

Criar menu interativo no terminal

Implementar padrão Repository

Migrar para ORM futuramente

📌 Conclusão

Este projeto demonstra como integrar Python com MySQL utilizando boas práticas básicas de arquitetura em camadas.

Ele serve como base para evoluir para:

APIs REST

Frameworks como Flask ou Django

Sistemas web completos
