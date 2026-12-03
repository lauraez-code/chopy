import sqlite3 as sql

conn = sql.connect("chopy_db")
cursor = conn.execute()
    

def login (email, senha, tem = False):

    clientes = cursor.fetchall('cliente')
    
    for i in clientes:
        
        if i['email'] == email and i['senha'] == senha:
            tem = True
            break
            
        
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
        return []

    else:
        return (nome, cpf, senha, rua_cliente, bairro_cliente, cidade_cliente, estado_cliente)
    
def salvar_cadastro_cliente(nome, cpf, senha, rua_cliente, bairro_cliente, cidade_cliente, estado_cliente):
    
    cursor("INSERT INTO cliente (nome, cpf, senha, rua_cliente, bairro_cliente, cidade_cliente, estado_cliente) VALUES (?,?,?,?,?,?,?)",
            nome, cpf, senha, rua_cliente, bairro_cliente, cidade_cliente, estado_cliente)
    conn.commit()

def cadastrar_loja(ja_existe = False):
    
    
    nome = input()
    cpf_cnpj = input()
    senha = input()
    data_cadastro = input()
    cidade_origem = input()
    estado_origem = input()

    
    lojas = cursor.fetchall('cliente')
    
    for i in lojas:
        
        if i['cpf_cnpj'] == cpf_cnpj:
            ja_existe = True
            break
        
        else:
            pass
    
    if ja_existe == True:
        return True

    else:
        return (nome, cpf_cnpj, senha, data_cadastro, cidade_origem, estado_origem)
    
def salvar_cadastro_loja(nome, cpf_cnpj, senha, data_cadastro, cidade_origem, estado_origem):
    
    cursor.execute("INSERT INTO cliente (nome, cpf_cnpj, senha, data_cadastro, cidade_origem, estado_origem) VALUES (?,?,?,?,?,?)",
                nome, cpf_cnpj, senha, data_cadastro, cidade_origem, estado_origem)
    conn.commit()

def fazer_pedido(id_cliente):
    
    produtos = cursor.fetchall('produto')
    
    produto = input()
    quantidade = input()
    data_pedido = input()
    forma_pagamento = input()
    codigo_cupom = input()
    
    id_produto = achar_id_produto(produto)
    
    valor = calcular_valor_pedido(id_produto, quantidade)
    
    
    
    
    
    
    
    
    
    
        #id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
        #data_pedido DATE NOT NULL,
        #alor_total NUMERIC (10,2) NOT NULL,
        #status TEXT NOT NULL,
        #orma_pagamento TEXT NOT NULL,
        #odigo_cupom INTEGER NULL REFERENCES cupom (codigo),
        #d_cliente INTEGER REFERENCES cliente (cpf))''')  



def calcular_valor_pedido(id_produto, quantidade):
    
    
    produtos = cursor.fetchall('produto')
    
    for i in produtos:
        if i['id'] == id_produto:
            preco = i['preco']
            estoque = i['estoque']
            break
        else:
            pass
    
        if estoque >= quantidade:
            valor_pedido = quantidade * preco
            return (valor_pedido)
        
        else:
            return []

def calcular_desconto(codigo_cupom)

def achar_id_produto(produto):
    
    produtos = cursor.fetchall('pedido')
    
    for i in produtos:
        
        if i['nome'] == produto:
            id_produto = i['id']
            tem = True
            break
        else:
            pass
    
    if tem == True:
        return (id_produto)
    
    else:
        return []

        
            
            
            
            

        

    
    
        
             
             
             
            
    cursor.execute("INSERT INTO pedido (data_pedido, valor_ ) VALUES (?,?,?,?,?,?)",
        nome, cpf_cnpj, senha, data_cadastro, cidade_origem, estado_origem)

    
    
    
        

    
    
    
