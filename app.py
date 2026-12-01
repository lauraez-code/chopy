import sqlite3 as sql

conn = sql.connect("chopy_db")
cursor = conn.execute()
    

def login (email, senha, tem = False):

    clientes = cursor.fetchall('cliente')
    
    for i in clientes:
        
        if i['email'] == email and i['senha'] == senha:
            break
            tem = True
        
        else:
            pass
    
    if tem == True:
        return True
    else:
        return False
    
    
    
def cadastrar_cliente(ja_existe = False):
    
    nome = input()
    cpf = input()
    senha = input()
    rua_cliente = input()
    bairro_cliente = input()
    cidade_cliente = input()
    estado_cliente = input()
    
    clientes = cursor.fetchall('cliente')
    
    for i in clientes:
        
        if i['cpf'] == cpf:
            ja_existe = True
            break
        
        else:
            pass
    
    if ja_existe == True:
        return True

    else:
        return (nome, cpf, senha, rua_cliente, bairro_cliente, cidade_cliente, estado_cliente)
    
def salvar_cadastro(nome, cpf, senha, rua_cliente, bairro_cliente, cidade_cliente, estado_cliente):
    
    cursor("INSERT INTO cliente (nome, cpf, senha, rua_cliente, bairro_cliente, cidade_cliente, estado_cliente) VALUES (?,?,?,?,?,?,?)",
            nome, cpf, senha, rua_cliente, bairro_cliente, cidade_cliente, estado_cliente)
    conn.commit()

def cadastrar_loja(ja_existe = False):
