import sqlite3

# Cria ou conecta ao banco
conn = sqlite3.connect('solucionapro.db') # O arquivo será criado na mesma pasta

# Cria um cursor para executar comandos SQL
cursor = conn.cursor()


# Confirma e fecha conexão
conn.commit()
conn.close()

print("Banco de dados criado com sucesso!")