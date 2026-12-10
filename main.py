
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
    salvar_pedido,
    salvar_pedido_produto,
    fazer_pedido,
    salvar_pedido_cupom,
    mostrar_produtos
)


def menu_principal():

    while True:

        print("\n========== CHOPY ==========")
        print("1 - Criar Conta")
        print("2 - Cadastrar loja")
        print("3 - Login cliente")
        print("4 - Login loja")
        print("0 - Sair")

        opcao = input("\nEscolha: ")

        if opcao == "1":

            dados = cadastrar_cliente()

            if dados is not None:
                salvar_cadastro_cliente(dados[0], dados[1], dados[2], dados[3], dados[4], dados[5], dados[6], dados[7])
                print("\nCadastro concluído com sucesso!")

        elif opcao == "2":

            dados = cadastrar_loja()

            if dados is not None:
                salvar_cadastro_loja(dados[0], dados[1], dados[2], dados[3], dados[4], dados[5])
                print("\nCadastro concluído com sucesso!")
                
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

            mostrar_produtos()
            dados = fazer_pedido(cpf)
            
            if dados is not None:
                
                print("\nPedido concluído com sucesso!")
                print(f"\nValor total: R${dados[1]},00")
                id_pedido = salvar_pedido(dados[0], dados[1], dados[2], dados[3], dados[4], dados[5])
                
                salvar_pedido_produto(id_pedido, dados[6])
                salvar_pedido_cupom(id_pedido, dados[5])
                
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
                salvar_cadastro_produto(dados[0], dados[1], dados[2], dados[3], dados[4])
                print("\nProduto cadastrado com sucesso!")

        elif opcao == "2":

            dados = cadastrar_cupom(id_loja)

            if dados is not None:
                salvar_cupom(dados[0], dados[1], dados[2], dados[3], dados[4])

        elif opcao == "0":
            break

        else:
            print("Opção inválida!")


menu_principal()
