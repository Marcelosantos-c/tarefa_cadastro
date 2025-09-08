# https://github.com/Marcelosantos-c/cadastro_alunos.py.git
alunos = [] 

while True:
    print("\n--- Cadastro de Alunos Simplificado ---")
    print("1 - Cadastrar Novo Aluno")
    print("2 - Listar Alunos Cadastrados")
    print("3 - Buscar Aluno por Matrícula")
    print("4 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        print("\n--- Cadastro de Novo Aluno ---")
        nome = input("Digite o nome do aluno: ")

        try:
            matricula = int(input("Digite a matrícula (somente números): "))
        except ValueError:
            print("Erro: A matrícula deve ser um número válido!")
            continue 

        curso = input("Digite o curso: ")

        aluno = {"nome": nome, "matricula": matricula, "curso": curso}
        alunos.append(aluno)
        print("Aluno cadastrado com sucesso!")

    elif opcao == "2":
        print("\n--- Lista de Alunos Cadastrados ---")
        if len(alunos) == 0:
            print("Nenhum aluno cadastrado ainda.")
        else:
            for aluno in alunos:
                print(f"Nome: {aluno['nome']}, Matrícula: {aluno['matricula']}, Curso: {aluno['curso']}")

    elif opcao == "3":
        print("\n--- Buscar Aluno por Matrícula ---")
        try:
            busca = int(input("Digite a matrícula para busca: "))
        except ValueError:
            print("Erro: A matrícula deve ser um número válido!")
            continue

        encontrado = False
        for aluno in alunos:
            if aluno["matricula"] == busca:
                print(f"Aluno encontrado: Nome: {aluno['nome']}, Curso: {aluno['curso']}")
                encontrado = True
                break

        if not encontrado:
            print("Aluno não encontrado.")

    elif opcao == "4":
        print("Saindo do sistema... Até logo!")
        break

    else:
        print("Opção inválida! Tente novamente.")