import sqlite3 as sql

conn = sql.connect("chopy_db")
cursor = conn.execute()
    

def login (email, senha, tem = False):

    cursor.execute('SELECT * FROM cliente')
    clientes = cursor.fetchall()
    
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

    cursor.execute('SELECT * FROM cliente')
    clientes = cursor.fetchall()
    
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

    
    cursor.execute('SELECT * FROM loja')
    lojas = cursor.fetchall()
    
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

def calcular_valor_pedido(id_produto, quantidade):
    
    cursor.execute('SELECT * FROM produto')
    produtos = cursor.fetchall()
    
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

def calcular_desconto(codigo_cupom, tem_cupom = False):

    cupons = cursor.fetchall('cupom')

    for i in cupons:

        if i['codigo'] == codigo_cupom:
            valor_desconto = i['valor_desconto']
            tem_cupom = True

        else:
            pass

    if tem_cupom == True:
        return valor_desconto

    else:
        return []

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

def verificar_estoque(quantidade, id_produto):

    tem_estoque = False
    produtos = cursor.fetchall('produto')

    for i in produtos:
        if i['id'] == id_produto:
            if i['estoque'] >= quantidade:
                tem_estoque = True
            else:
                pass
        else:
            pass

    if tem_estoque == True:
        return True

    else:
        return False
    
def fazer_pedido(id_cliente):
    
    produto = input()
    quantidade = input()
    data_pedido = input()
    forma_pagamento = input()
    codigo_cupom = input()
    
    id_produto = achar_id_produto(produto)

    tem_estoque = verificar_estoque(quantidade, id_produto)

    if tem_estoque == True:

        status = 'Entrega'
        valor_total = calcular_valor_pedido(id_produto, quantidade)
        
        if codigo_cupom == 'N':
            pass

        else:
            valor_desconto = calcular_desconto(codigo_cupom)
            valor_total -= valor_desconto

        return data_pedido, valor_total, status, forma_pagamento, id_cliente

    else:
        return []
    
def salvar_pedido(data_pedido, valor_total, status, forma_pagamento, id_cliente):
    
    cursor.execute("INSERT INTO pedido (data_pedido, valor_total, status, forma_pagamento, id_cliente) VALUES (?,?,?,?,?)",
        data_pedido, valor_total, status, forma_pagamento, id_cliente)

def cadastrar_produto(id_loja):
    
    nome = input()
    descricao = input()
    preco = input()
    estoque =input()

    cursor.execute("INSERT INTO produto (nome, descricao, preco, estoque, id_loja) VALUES (?,?,?,?,?)",
        nome, descricao, preco, estoque, id_loja)
    conn.commit()

def cadastrar_cupom():

    codigo = input()
    valor_min_gasto = input()
    valor_desconto = input()
    data_expiracao = input()

    ja_tem = False

    cursor.execute('SELECT * FROM cupom')
    cupom = cursor.fetchall()

    for i in cupom:
        if i['codigo'] == codigo:
            ja_tem = True
        else:
            pass

    if ja_tem == True:
        return []
    else:
        return (codigo, valor_min_gasto, valor_desconto, data_expiracao)


def salvar_cupom(codigo, valor_min_gasto, valor_desconto, data_expiracao):

    cursor("INSERT INTO cupom (codigo, valor_min_gasto, valor_desconto, data_expiracao) VALUES (?,?,?,?)", 
           codigo, valor_min_gasto, valor_desconto, data_expiracao)    

