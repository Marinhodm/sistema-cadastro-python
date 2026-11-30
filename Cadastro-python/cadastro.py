
cadastros = []

while True:
    print("\n===== SISTEMA DE CADASTRO =====")
    print("1 - Cadastrar pessoa")
    print("2 - Listar cadastros")
    print("3 - Consultar cadastro")
    print("4 - Atualizar cadastro")
    print("5 - Excluir cadastro")
    print("0 - Sair")

    opcao = input("\nEscolha uma opção: ")

    if opcao == "1":
        print("\n--- NOVO CADASTRO ---")

        nome = input("Nome: ")
        idade = int(input("Idade: "))
        email = input("E-mail: ")
        telefone = input("Telefone: ")
        cidade = input("Cidade: ")

        pessoa = {
            "nome": nome,
            "idade": idade,
            "email": email,
            "telefone": telefone,
            "cidade": cidade
        }

        cadastros.append(pessoa)

        print("\nCadastro realizado com sucesso!")

    elif opcao == "2":
        print("\n--- LISTA DE CADASTROS ---")

        if len(cadastros) == 0:
            print("Nenhum cadastro encontrado.")
        else:
            for i, pessoa in enumerate(cadastros):
                print("\nCadastro:", i + 1)
                print("Nome:", pessoa["nome"])
                print("Idade:", pessoa["idade"])
                print("E-mail:", pessoa["email"])

    elif opcao == "3":
        print("\n--- CONSULTAR CADASTRO ---")

        nome_busca = input("Digite o nome: ")
        encontrado = False

        for pessoa in cadastros:
            if pessoa["nome"].lower() == nome_busca.lower():
                print("\nNome:", pessoa["nome"])
                print("Idade:", pessoa["idade"])
                print("E-mail:", pessoa["email"])
                print("Telefone:", pessoa["telefone"])
                print("Cidade:", pessoa["cidade"])
                encontrado = True

        if not encontrado:
            print("Cadastro não encontrado.")

    elif opcao == "4":
        print("\n--- ATUALIZAR CADASTRO ---")

        nome_busca = input("Nome da pessoa: ")
        encontrado = False

        for pessoa in cadastros:
            if pessoa["nome"].lower() == nome_busca.lower():
                pessoa["email"] = input("Novo e-mail: ")
                pessoa["telefone"] = input("Novo telefone: ")

                print("Cadastro atualizado!")
                encontrado = True
                break

        if not encontrado:
            print("Cadastro não encontrado.")

    elif opcao == "5":
        print("\n--- EXCLUIR CADASTRO ---")

        nome_busca = input("Nome da pessoa: ")
        encontrado = False

        for pessoa in cadastros:
            if pessoa["nome"].lower() == nome_busca.lower():
                cadastros.remove(pessoa)
                print("Cadastro excluído com sucesso!")
                encontrado = True
                break

        if not encontrado:
            print("Cadastro não encontrado.")

    elif opcao == "0":
        print("\nEncerrando o sistema...")
        break

    else:
        print("\nOpção inválida! Tente novamente.")
