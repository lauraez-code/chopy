import sqlite3 as sql
from datetime import date, datetime

conn = sql.connect("chopy.db")
conn.row_factory = sql.Row

cursor = conn.cursor()
    
##################################################################################################################

def login_cliente(email, senha):

    cursor.execute("""
        SELECT * FROM cliente
        WHERE email = ? AND senha = ?
    """, (email, senha))

    cliente = cursor.fetchone()

    if cliente:
        return cliente['cpf']

    return None

##################################################################################################################
def login_loja(cpf_cnpj, senha):
    
    cursor.execute("""
        SELECT * FROM loja
        WHERE cpf_cnpj = ? AND senha = ?
    """, (cpf_cnpj, senha))

    lojas = cursor.fetchone()

    if lojas:
        return lojas['id']

    return []

##################################################################################################################

    
def cadastrar_cliente(ja_existe = False):
    
    nome = input('\nNome: ')
    cpf = input('CPF: ')
    senha = input('Senha: ')
    email = input('Email: ')
    rua_cliente = input('Rua: ')
    bairro_cliente = input('Bairro: ')
    cidade_cliente = input('Cidade: ')
    estado_cliente = input('Estado: ')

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
        return (nome, cpf,  email, senha, rua_cliente, bairro_cliente, cidade_cliente, estado_cliente)

##################################################################################################################
    
def salvar_cadastro_cliente(nome, cpf, email, senha, rua_cliente, bairro_cliente, cidade_cliente, estado_cliente):
    
    cursor.execute("INSERT INTO cliente (nome, cpf, email, senha, rua_cliente, bairro_cliente, cidade_cliente, estado_cliente) VALUES (?,?,?,?,?,?,?,?)",
            (nome, cpf, email, senha, rua_cliente, bairro_cliente, cidade_cliente, estado_cliente))
    conn.commit()

##################################################################################################################

def cadastrar_loja(ja_existe = False):
    
    
    nome = input('\nNome: ')
    cpf_cnpj = input('CPF/CNPJ: ')
    senha = input('Senha: ')
    data_cadastro = date.today()
    cidade_origem = input('Cidade origem: ')
    estado_origem = input('Estado origem: ')

    
    cursor.execute('SELECT * FROM loja')
    lojas = cursor.fetchall()
    
    for i in lojas:
        
        if i['cpf_cnpj'] == cpf_cnpj:
            ja_existe = True
            break
        
        else:
            pass
    
    if ja_existe == True:
        return None

    else:
        return (nome, cpf_cnpj, senha, data_cadastro, cidade_origem, estado_origem)

##################################################################################################################
    
def salvar_cadastro_loja(nome, cpf_cnpj, senha, data_cadastro, cidade_origem, estado_origem):
    
    cursor.execute("INSERT INTO loja (nome, cpf_cnpj, senha, data_cadastro, cidade_origem, estado_origem) VALUES (?,?,?,?,?,?)",
                (nome, cpf_cnpj, senha, data_cadastro, cidade_origem, estado_origem))
    conn.commit()

##################################################################################################################

def calcular_valor_pedido(id_produto, quantidade):
    
    cursor.execute('SELECT preco FROM produto WHERE id = ?', (id_produto,))
    preco = cursor.fetchone()

    valor_pedido = quantidade * preco['preco']

    return valor_pedido

##################################################################################################################

def achar_estoque(id_produto):

    cursor.execute('SELECT estoque FROM produto WHERE id = ?', (id_produto,))
    estoque = cursor.fetchone()

    if estoque is None:
        return None

    else:
        return estoque['estoque']

##################################################################################################################


def verificar_estoque(quantidade, estoque):

    if quantidade > estoque:
        return False

    else:
        return True

##################################################################################################################

def calcular_desconto(codigo_cupom, tem_cupom = False):

    cursor.execute('SELECT * FROM cupom')
    cupons = cursor.fetchall()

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

##################################################################################################################

def achar_id_produto(produto):

    cursor.execute('SELECT id FROM produto WHERE nome = ?',(produto,))

    id_produto = cursor.fetchone()

    return id_produto['id']

##################################################################################################################

def fazer_pedido(cpf_cliente):
    
    produto = input('\nNome produto: ')
    quantidade = int(input('Quantidade: '))
    data_pedido = date.today()
    forma_pagamento = input('Forma pagamento: ')
    codigo_cupom = input('Código cupom (Digite "N" caso não tenha): ')
    
    id_produto = achar_id_produto(produto)
    estoque = achar_estoque(id_produto)

    tem_estoque = verificar_estoque(quantidade, estoque)

    cursor.execute('SELECT estoque FROM produto WHERE id = ?', (id_produto,))

    if tem_estoque == True:

        status = 'Entrega'
        valor_total = calcular_valor_pedido(id_produto, quantidade)
        atualizar_estoque(id_produto, quantidade, estoque)
        
        if codigo_cupom == 'N':
            codigo_cupom = None

        else:
            valor_desconto = calcular_desconto(codigo_cupom)
            valor_total -= valor_desconto

        return data_pedido, valor_total, status, forma_pagamento, cpf_cliente, codigo_cupom, id_produto

    else:
        return None

##################################################################################################################
    
def salvar_pedido(data_pedido, valor_total, status, forma_pagamento, cpf_cliente, codigo_cupom):
    
    cursor.execute("INSERT INTO pedido (data_pedido, valor_total, status, forma_pagamento, cpf_cliente, codigo_cupom) VALUES (?,?,?,?,?,?)",
        (data_pedido, valor_total, status, forma_pagamento, cpf_cliente, codigo_cupom))
    conn.commit()
    
    id_pedido = cursor.lastrowid
    
    return id_pedido

##################################################################################################################

def cadastrar_produto(id_loja):
    
    nome = input('\nNome: ')
    descricao = input('Descrição: ')
    preco = float(input('Preço: '))
    estoque = int(input('Estoque: '))

    return (nome, descricao, preco, estoque, id_loja)

##################################################################################################################

def salvar_cadastro_produto(nome, descricao, preco, estoque, id_loja):

    cursor.execute("INSERT INTO produto (nome, descricao, preco, estoque, id_loja) VALUES (?,?,?,?,?)",
        (nome, descricao, preco, estoque, id_loja))
    conn.commit()

##################################################################################################################

def cadastrar_cupom(id_loja):

    codigo = input('\nCódigo: ')
    valor_min_gasto = float(input('Valor mínimo gasto: '))
    valor_desconto = float(input('Valor desconto: '))
    data_expiracao = input('Data expiração: ')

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
        return (codigo, valor_min_gasto, valor_desconto, data_expiracao, id_loja)
    
##################################################################################################################


def salvar_cupom(codigo, valor_min_gasto, valor_desconto, data_expiracao, id_loja):

    cursor.execute("INSERT INTO cupom (codigo, valor_min_gasto, valor_desconto, data_expiracao, id_loja) VALUES (?,?,?,?,?)", 
           (codigo, valor_min_gasto, valor_desconto, data_expiracao, id_loja))
    conn.commit()

##################################################################################################################

def atualizar_estoque(id_produto, quantidade, estoque):

    estoque = estoque - quantidade

    cursor.execute('UPDATE produto SET estoque = ? WHERE id = ?', (estoque, id_produto,))
    conn.commit()

##################################################################################################################

def verificar_cupom(codigo):

    cursor.execute('SELECT * FROM cupom WHERE codigo = ?', (codigo,))

    cupom = cursor.fetchone()

    if cupom is not None:
        return (cupom[0], cupom[1], cupom[2], cupom[3], cupom[4])

    else: return None

##################################################################################################################

from datetime import date, datetime

def verificar_validade_cupom(cupom):
    data_expiracao = datetime.strptime(
        cupom[3], "%d/%m/%Y"
    ).date()

    if data_expiracao < date.today():
        return False

    else:
        return True

##################################################################################################################

def verificar_valor_minimo(cupom, valor_total):
    if valor_total >= cupom[1]:
        return True

    return False

##################################################################################################################

def salvar_pedido_produto(id_pedido, id_produto):
    cursor.execute("""
        INSERT INTO pedido_produto
        (id_pedido, id_produto)
        VALUES (?, ?)
    """, (id_pedido, id_produto))

    conn.commit()

##################################################################################################################

def salvar_pedido_cupom(id_pedido, codigo_cupom):
    cursor.execute("""
        INSERT INTO pedido_cupom
        (id_pedido, codigo_cupom)
        VALUES (?, ?)
    """, (id_pedido, codigo_cupom))

    conn.commit()

##################################################################################################################

def mostrar_produtos():

    cursor.execute ('SELECT * FROM produto')

    produtos = cursor.fetchall()

    print("==================================")
    print("\n>> Produtos disponíveis:")
    for i in produtos:

        print(f'\n{i['nome']}')

        print(f'\n>> R${i['preco']},00')
        print(f'Descrição: {i['descricao']}')
        print("==================================")
