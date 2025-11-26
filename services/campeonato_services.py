from config.db import criar_conexao

# --- FUNÇÕES DE CRIAÇÃO ---

def criar_time(nome_equipe):
    conn = criar_conexao()
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO equipes (nome_equipe) VALUES (%s)", (nome_equipe,))
        conn.commit()
        print(f"Time '{nome_equipe}' criado com sucesso!")
    except Exception as e:
        print(f"Erro: {e}")
    finally:
        cursor.close(); conn.close()

def criar_campeonato(nome, categoria):
    conn = criar_conexao()
    cursor = conn.cursor()
    try:
        sql = "INSERT INTO campeonato (nome_campeonato, categoria) VALUES (%s, %s)"
        cursor.execute(sql, (nome, categoria))
        conn.commit()
        print("Campeonato criado com sucesso!")
    except Exception as e:
        print(f"Erro: {e}")
    finally:
        cursor.close(); conn.close()

def inscrever_time(id_equipe, id_campeonato):
    conn = criar_conexao()
    cursor = conn.cursor()
    try:
        sql = "INSERT INTO inscricoes (id_equipe, id_campeonato, data_inscricao) VALUES (%s, %s, CURRENT_DATE)"
        cursor.execute(sql, (id_equipe, id_campeonato))
        conn.commit()
        print("Time inscrito com sucesso!")
    except Exception as e:
        print(f"Erro ao inscrever: {e}")
    finally:
        cursor.close(); conn.close()

def adicionar_jogador(cpf, nome, idade, estado, id_equipe, telefone):
    conn = criar_conexao()
    cursor = conn.cursor()
    try:
        sql = """
            INSERT INTO jogadores (cpf, nome, idade, estado, id_equipe, telefone)
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        cursor.execute(sql, (cpf, nome, idade, estado, id_equipe, telefone))
        conn.commit()
        print(f"Jogador {nome} cadastrado com sucesso!")
    except Exception as e:
        print(f"Erro ao cadastrar jogador: {e}")
    finally:
        cursor.close(); conn.close()

def registrar_partida(id_campeonato, id_equipe, id_adversario, resultado):
    conn = criar_conexao()
    cursor = conn.cursor()
    try:
        sql = """
            INSERT INTO classificacao (id_campeonato, id_equipe, id_adversario, resultado)
            VALUES (%s, %s, %s, %s)
        """
        cursor.execute(sql, (id_campeonato, id_equipe, id_adversario, resultado))
        conn.commit()
        print("Resultado registrado com sucesso!")
    except Exception as e:
        print(f"Erro ao registrar partida: {e}")
    finally:
        cursor.close(); conn.close()

# --- FUNÇÕES DE LISTAGEM E BUSCA ---

def listar_todos_times():
    conn = criar_conexao()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT id_equipe, nome_equipe FROM equipes ORDER BY nome_equipe")
        return cursor.fetchall()
    finally:
        cursor.close(); conn.close()

def listar_todos_jogadores():
    conn = criar_conexao()
    cursor = conn.cursor()
    try:
        # JOIN 1: Traz o nome do time baseando-se no id_equipe
        sql = """
            SELECT j.nome, j.idade, e.nome_equipe, j.estado
            FROM jogadores j
            JOIN equipes e ON j.id_equipe = e.id_equipe
            ORDER BY e.nome_equipe, j.nome
        """
        cursor.execute(sql)
        return cursor.fetchall()
    finally:
        cursor.close(); conn.close()

def listar_resultados():
    conn = criar_conexao()
    cursor = conn.cursor()
    try:
        # AQUI ESTÁ O NOVO JOIN MÚLTIPLO:
        # 1. Join com campeonato para pegar o nome do torneio
        # 2. Join com equipes (apelido t1) para pegar nome do time principal
        # 3. Join com equipes (apelido t2) para pegar nome do adversário
        sql = """
            SELECT 
                camp.nome_campeonato, 
                t1.nome_equipe, 
                t2.nome_equipe, 
                c.resultado
            FROM classificacao c
            JOIN campeonato camp ON c.id_campeonato = camp.id_campeonato
            JOIN equipes t1 ON c.id_equipe = t1.id_equipe
            JOIN equipes t2 ON c.id_adversario = t2.id_equipe
            ORDER BY camp.nome_campeonato, c.id_classificacao DESC
        """
        cursor.execute(sql)
        return cursor.fetchall()
    finally:
        cursor.close(); conn.close()

def buscar_times_sql(termo_busca):
    conn = criar_conexao()
    cursor = conn.cursor()
    try:
        termo = f"%{termo_busca}%"
        sql = "SELECT id_equipe, nome_equipe FROM equipes WHERE nome_equipe ILIKE %s"
        cursor.execute(sql, (termo,))
        return cursor.fetchall()
    except Exception as e:
        print(f"Erro na busca: {e}")
        return []
    finally:
        cursor.close(); conn.close()

def buscar_campeonatos_sql(termo_busca):
    conn = criar_conexao()
    cursor = conn.cursor()
    try:
        termo = f"%{termo_busca}%"
        sql = "SELECT id_campeonato, nome_campeonato FROM campeonato WHERE nome_campeonato ILIKE %s"
        cursor.execute(sql, (termo,))
        return cursor.fetchall()
    except Exception as e:
        print(f"Erro na busca: {e}")
        return []
    finally:
        cursor.close(); conn.close()