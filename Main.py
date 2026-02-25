

from models.User import User
from Dao.User_dao import UserDao

dao = UserDao()

while True:
    print("\n===== MENU =====")
    print("1 - Criar usuário")
    print("2 - Listar usuários")
    print("3 - Buscar usuário por ID")
    print("4 - Atualizar usuário")
    print("5 - Deletar usuário")
    print("0 - Sair")

    option = input("Escolha uma opção: ")

    # CREATE
    if option == "1":
        name = input("Nome: ")
        email = input("Email: ")
        user = User(name=name, email=email)
        dao.save(user)
        print("Usuário criado com sucesso.")

    # READ - listar
    elif option == "2":
        users = dao.view()
        for u in users:
            print(u.id, u.name, u.email)

    # READ - buscar
    elif option == "3":
        user_id = int(input("Digite o ID: "))
        user = dao.find_by_id(user_id)

        if user:
            print(user.id, user.name, user.email)
        else:
            print("Usuário não encontrado.")

    # UPDATE
    elif option == "4":
        user_id = int(input("ID do usuário: "))
        name = input("Novo nome: ")
        email = input("Novo email: ")

        user = User(id=user_id, name=name, email=email)

        if dao.update(user):
            print("Atualizado com sucesso.")
        else:
            print("Usuário não encontrado.")

    # DELETE
    elif option == "5":
        user_id = int(input("ID para deletar: "))

        if dao.delete(user_id):
            print("Deletado com sucesso.")
        else:
            print("Usuário não encontrado.")

    elif option == "0":
        break