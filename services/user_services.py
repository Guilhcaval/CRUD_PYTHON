from config.db import criar_conexao
from config.crypt import checar_password, criptografar

def insert_user(email: str, password: str):
    try:
        conn = criar_conexao()
        cursor = conn.cursor()
        # Bcrypt retorna bytes, precisamos decodificar para salvar em VARCHAR
        password_hash = criptografar(password).decode('utf-8') 
        
        # SQL ajustado para os nomes da tabela criada (email, senha)
        sql = "INSERT INTO usuarios (email, senha) VALUES (%s, %s)"
        cursor.execute(sql, (email, password_hash))
        conn.commit()
        print("Usuário cadastrado com sucesso!")
    except Exception as e:
        print(f"Erro ao cadastrar usuário: {e}")
    finally:
        if 'cursor' in locals(): cursor.close()
        if 'conn' in locals(): conn.close()

def login(email: str, password: str):
    try:
        conn = criar_conexao()
        cursor = conn.cursor()
        # Selecionamos TUDO (*) para ter o ID, Email e Senha disponíveis
        sql = "SELECT * FROM usuarios WHERE email = %s"
        cursor.execute(sql, (email,))
        user = cursor.fetchone() 
        
        # user[2] é a coluna 'senha' no banco. Convertemos para bytes para o bcrypt checar
        if user and checar_password(password, user[2].encode('utf-8')):
            print("Login bem-sucedido!")
            return user # Retorna (id, email, senha)
        else:
            return None
    except Exception as e:
        print(f"Erro ao fazer login: {e}")
        return None
    finally:
        if 'cursor' in locals(): cursor.close()
        if 'conn' in locals(): conn.close()