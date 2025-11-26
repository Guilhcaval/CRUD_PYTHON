from config.db import criar_conexao
from config.crypt import checar_password, criptografar

def insert_user(email: str, password: str):
    try:
        conn = criar_conexao()
        cursor = conn.cursor()
        password = criptografar(password)
        sql = "INSERT INTO usuarios (email, password) VALUES (%s, %s)"
        cursor.execute(sql, (email, password))
        conn.commit()
        print("Usuário cadastrado com sucesso!")


    except Exception as e:
        print(f"Erro ao cadastrar usuário: {e}")
    finally:
        cursor.close()
        conn.close()

def login(email: str, password: str):
    try:
        conn = criar_conexao()
        cursor = conn.cursor()
        sql = "SELECT password FROM usuarios WHERE email = %s"
        cursor.execute(sql, (email,))
        user = cursor.fetchone() 
        if user and checar_password(password, bytes(user[2])):
            print("Login bem-sucedido!")
            return user

    except Exception as e:
        print(f"Erro ao fazer login: {e}")
        return False
    finally:
        cursor.close()
        conn.close()