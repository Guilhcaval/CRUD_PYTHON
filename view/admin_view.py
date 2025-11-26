import os
import time
from services.campeonato_services import (
    criar_time, criar_campeonato, inscrever_time, adicionar_jogador, 
    registrar_partida, listar_todos_times, listar_todos_jogadores, listar_resultados,
    buscar_times_sql, buscar_campeonatos_sql
)

def selecionar_id_da_busca(lista_resultados, tipo_item):
    qtd = len(lista_resultados)
    
    if qtd == 0:
        print(f"Nenhum {tipo_item} encontrado com esse nome.")
        return None
    elif qtd == 1:
        item = lista_resultados[0]
        print(f"Selecionado: {item[1]} (ID {item[0]})")
        return item[0]
    else:
        print(f"\nForam encontrados {qtd} {tipo_item}s:")
        for i, item in enumerate(lista_resultados):
            print(f"{i+1} - {item[1]} (ID: {item[0]})")
            
        try:
            escolha = int(input(f"Digite o NUMERO da opcao (1 a {qtd}): "))
            if 1 <= escolha <= qtd:
                return lista_resultados[escolha-1][0]
            else:
                print("Opcao invalida.")
                return None
        except ValueError:
            print("Entrada invalida.")
            return None

def painel_admin(user_auth):
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print(f"Bem vindo: {user_auth[1]}") 
        print("\n--- MENU ---")
        print("1 - Criar Times")
        print("2 - Criar Campeonato")
        print("3 - Adicionar Jogadores aos Times")
        print("4 - Inscrever Times no Campeonato")
        print("5 - Listar todos os Times")
        print("6 - Listar todos os Jogadores")
        print("7 - Registrar Resultado de Partida")
        print("8 - Ver Resultados dos Jogos")
        print("9 - Sair")

        opcao = input("\nDigite a opcao: ")

        if opcao == '1':
            nome = input("Nome do Time: ")
            criar_time(nome)

        elif opcao == '2':
            nome = input("Nome do Campeonato: ")
            cat = input("Categoria: ")
            criar_campeonato(nome, cat)

        elif opcao == '3':
            termo = input("Digite o nome do Time: ")
            res = buscar_times_sql(termo)
            id_equipe = selecionar_id_da_busca(res, "time")
            
            if id_equipe:
                cpf = input("CPF: ")
                nome_jog = input("Nome do Jogador: ")
                idade = int(input("Idade: "))
                estado = input("Estado (ex: RJ): ")
                tel = input("Telefone: ")
                adicionar_jogador(cpf, nome_jog, idade, estado, id_equipe, tel)

        elif opcao == '4':
            t_camp = input("Nome do Campeonato: ")
            id_camp = selecionar_id_da_busca(buscar_campeonatos_sql(t_camp), "campeonato")
            if not id_camp: time.sleep(1); continue

            t_time = input("Nome do Time: ")
            id_time = selecionar_id_da_busca(buscar_times_sql(t_time), "time")
            
            if id_time:
                inscrever_time(id_time, id_camp)

        elif opcao == '5':
            print("\n--- TIMES CADASTRADOS ---")
            times = listar_todos_times()
            for t in times:
                print(f"ID {t[0]}: {t[1]}")
            input("\nPressione Enter para voltar...")

        elif opcao == '6':
            print("\n--- JOGADORES CADASTRADOS ---")
            jogadores = listar_todos_jogadores()
            print(f"{'NOME':<30} | {'IDADE':<5} | {'TIME':<20} | {'UF'}")
            print("-" * 65)
            for j in jogadores:
                print(f"{j[0]:<30} | {j[1]:<5} | {j[2]:<20} | {j[3]}")
            input("\nPressione Enter para voltar...")

        elif opcao == '7':
            print("\n--- REGISTRAR RESULTADO ---")
            tc = input("Busque o Campeonato: ")
            id_camp = selecionar_id_da_busca(buscar_campeonatos_sql(tc), "campeonato")
            if not id_camp: time.sleep(1); continue

            t1 = input("Busque o Time 1: ")
            id_time1 = selecionar_id_da_busca(buscar_times_sql(t1), "time")
            if not id_time1: time.sleep(1); continue
            
            t2 = input("Busque o Time 2 (Adversario): ")
            id_time2 = selecionar_id_da_busca(buscar_times_sql(t2), "time")
            if not id_time2: time.sleep(1); continue

            if id_time1 == id_time2:
                print("Erro: Um time nao pode jogar contra si mesmo.")
                time.sleep(2); continue

            res = input("Digite o Resultado (Vitoria/Derrota/Empate): ").capitalize()
            registrar_partida(id_camp, id_time1, id_time2, res)
            time.sleep(1)

        elif opcao == '8':
            print("\n--- HISTORICO DE PARTIDAS ---")
            resultados = listar_resultados()
            if not resultados:
                print("Nenhum jogo registrado ainda.")
            else:
                # Cabeçalho da tabela
                print(f"{'CAMPEONATO':<20} | {'TIME':<15} | {'RESULTADO':<10} | {'ADVERSARIO'}")
                print("-" * 70)
                for r in resultados:
                    # r[0]=Camp, r[1]=Time1, r[2]=Time2, r[3]=Resultado
                    # A query retorna (camp, time1, time2, resultado)
                    print(f"{r[0]:<20} | {r[1]:<15} | {r[3]:<10} | {r[2]}")
            
            input("\nPressione Enter para voltar...")

        elif opcao == '9':
            break