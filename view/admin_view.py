import os 
import time



def painel_admin(user_auth):
    while True:
        print("------------|MENU INICIAL|------------")
        print(f"Bem vindo: {user_auth[1]} \n\n >Escolha uma opção<\n")
        print("1- Criar Times \n2- Criar Campeonato \n3- Adicionar Jogadores aos Times \n4- Adicionar Times ao Campeonato \n5- Iniciar Campeonato \n6- Ver Tabela de Classificação")
        print("7- Remover Jogador do Time \n8- Remover Time do Campeonato \n9- Sair")

        opcao = input("Digite o número da opção: ")
        os.system('cls')

        if opcao == '1':
            nome_time = input("Digite o nome do time: ")
            