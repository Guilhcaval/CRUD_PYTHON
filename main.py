import time
import os
import getpass

from services.user_services import insert_user, login
from view.admin_view import painel_admin

while True:

    print("\n--------|TELA INICIAL DO CAMPEONATO|--------\n\nSelecione uma opção" )
    print("1 - Criar Novo Usuário \n2 - Entrar \n3 - Sair do Sistema")
    opcao = int(input("Digite a opção: "))
    os.system('cls')

    if(opcao == 1):
        print("--------|CADASTRO DE USUÁRIO|--------")
        email = input("Digite o seu email: ")
        password = getpass.getpass("Digite sua senha: ")
        time.sleep(0.8)
        os.system('cls')

        insert_user(email, password)
    elif(opcao == 2):
        print("--------|LOGIN DE USUÁRIO|--------")
        email = input("Digite o seu email: ")
        password = getpass.getpass("Digite sua senha: ")
        user_auth = login(email, password)
        time.sleep(0.8)
        os.system('cls')

        if(user_auth):
            painel_admin(user_auth)
        else:
            print(user_auth)
            print("Usuário ou senha invalidos")
    elif(opcao == 3):
        break
    else:
        print("Digite uma opção valida!")