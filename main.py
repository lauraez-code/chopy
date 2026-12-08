
from app import (
    cadastrar_cliente,
    salvar_cadastro_cliente,
    cadastrar_loja,
    salvar_cadastro_loja,
    login_cliente,
    login_loja,
    cadastrar_produto,
    salvar_cadastro_produto,
    cadastrar_cupom,
    salvar_cupom,
    achar_id_produto,
    verificar_estoque,
    calcular_valor_pedido
)


def menu_principal():

    while True:

        print("\n========== CHOPY ==========")
        print("1 - Cadastrar cliente")
        print("2 - Cadastrar loja")
        print("3 - Login cliente")
        print("4 - Login loja")
        print("0 - Sair")

        opcao = input("\nEscolha: ")

        if opcao == "1":

            dados = cadastrar_cliente()

            if dados is not None:
                salvar_cadastro_cliente(dados)

        elif opcao == "2":

            dados = cadastrar_loja()

            if dados is not None:
                salvar_cadastro_loja(dados)

        elif opcao == "3":

            email = input("E-mail: ")
            senha = input("Senha: ")

            cpf = login_cliente(email, senha)

            if cpf is not None:
                print("\nLogin realizado com sucesso!")
                menu_cliente(cpf)
            else:
                print("\nE-mail ou senha incorretos!")

        elif opcao == "4":

            cnpj_cpf = input("CPF/CNPJ da loja: ")
            senha = input("Senha: ")

            id_loja = login_loja(cnpj_cpf, senha)

            if id_loja is not None:
                print("\nLogin realizado com sucesso!")
                menu_loja(id_loja)
            else:
                print("\nDados incorretos!")

        elif opcao == "0":
            print("\nObrigado por utilizar o Chopy!")
            break

        else:
            print("\nOpção inválida!")


def menu_cliente(cpf):

    while True:

        print("\n========== MENU CLIENTE ==========")
        print("1 - Consultar e testar compra")
        print("0 - Sair da conta")

        opcao = input("\nEscolha: ")

        if opcao == "1":

            nome = input("Nome do produto: ")

            try:
                quantidade = int(input("Quantidade: "))
            except ValueError:
                print("Digite uma quantidade válida!")
                continue

            if quantidade <= 0:
                print("A quantidade deve ser maior que zero!")
                continue

            id_produto = achar_id_produto(nome)

            if id_produto is None:
                print("Produto não encontrado!")
                continue

            if verificar_estoque(quantidade, id_produto):

                valor = calcular_valor_pedido(
                    id_produto,
                    quantidade
                )

                print("\nProduto encontrado!")
                print("Valor total: R$", valor)

                print(
                    "\nEsta opção apenas consulta o valor. "
                    "O salvamento do pedido deve ser conectado "
                    "às funções de pedido do app.py."
                )

            else:
                print("Estoque insuficiente!")

        elif opcao == "0":
            break

        else:
            print("Opção inválida!")


def menu_loja(id_loja):

    while True:

        print("\n========== MENU LOJA ==========")
        print("1 - Cadastrar produto")
        print("2 - Cadastrar cupom")
        print("0 - Sair da conta")

        opcao = input("\nEscolha: ")

        if opcao == "1":

            dados = cadastrar_produto(id_loja)

            if dados is not None:
                salvar_cadastro_produto(dados)

        elif opcao == "2":

            dados = cadastrar_cupom(id_loja)

            if dados is not None:
                salvar_cupom(dados)

        elif opcao == "0":
            break

        else:
            print("Opção inválida!")


menu_principal()
