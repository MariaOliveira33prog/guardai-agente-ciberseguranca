import sqlite3

# Cria um banco de teste simples, se ainda não existir
conn = sqlite3.connect("usuarios.db")
cursor = conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS usuarios (usuario TEXT, senha TEXT)")
cursor.execute("INSERT INTO usuarios VALUES ('joao', '123456')")
conn.commit()

# Login do usuário
usuario = input("Usuário: ")
senha = input("Senha: ")

# Parâmetros são enviados separadamente; o SQLite não os interpreta como SQL.
query = "SELECT 1 FROM usuarios WHERE usuario = ? AND senha = ?"
cursor.execute(query, (usuario, senha))
resultado = cursor.fetchone()

if resultado:
    print("Login bem-sucedido!")
else:
    print("Usuário ou senha inválidos.")

conn.close()
