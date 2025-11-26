import psycopg2

def criar_conexao():
    try:
        conn = psycopg2.connect(
            dbname="CampeonatoDB",
            user="postgres",
            password="2808006.",
            host="localhost",
            port="5432"
        )
        return conn
    except Exception as e:
        print(f"Erro ao conectar ao banco de dados: {e}")
        