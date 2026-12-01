import sqlite3

# cria/abre o arquivo loja.db na mesma pasta do projeto
conexao = sqlite3.connect("escola.db")
cursor = conexao.cursor()

# cria a tabela, se ela ainda não existir
cursor.execute("""
CREATE TABLE IF NOT EXISTS alunos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    turma TEXT NOT NULL,
    idade INTEGER NOT NULL
)
""")
conexao.commit()


def cadastrar_aluno():
    print("\n--- CADASTRAR ALUNO ---")
    nome = input("Nome do aluno: ")
    turma = input("Turma: ")
    idade = int(input("Idade: "))

    cursor.execute(
        "INSERT INTO alunos (nome, turma, idade) VALUES (?, ?, ?)",
        (nome, turma, idade)
    )
    conexao.commit()
    print("Aluno cadastrado com sucesso!\n")


def listar_aluno():
    print("\n--- LISTA DE ALUNOS ---")
    cursor.execute("SELECT * FROM alunos")
    alunos = cursor.fetchall()

    if len(alunos) == 0:
        print("Nenhum aluno cadastrado.\n")
    else:
        for aluno in alunos:
            print(f"ID: {aluno[0]}")
            print(f"Nome: {aluno[1]}")
            print(f"Turma: {aluno[2]}")
            print(f"Idade: {aluno[3]}")
            print("-" * 30)
        print()


def atualizar_aluno():
    print("\n--- ATUALIZAR ALUNO ---")
    id_aluno = int(input("ID do aluno: "))
    nome = input("Novo nome: ")
    turma = input("Nova Turma: ")
    idade = int(input("Nova idade: "))

    cursor.execute(
        "UPDATE alunos SET nome = ?, turma = ?, idade = ? WHERE id = ?",
        (nome, turma, idade, id_aluno)
    )
    conexao.commit()

    if cursor.rowcount == 0:
        print("Aluno não encontrado.\n")
    else:
        print("Aluno atualizado com sucesso!\n")


def excluir_aluno():
    print("\n--- EXCLUIR ALUNO ---")
    id_aluno = int(input("ID do aluno: "))

    cursor.execute("DELETE FROM alunos WHERE id = ?", (id_aluno,))
    conexao.commit()

    if cursor.rowcount == 0:
        print("Aluno não encontrado.\n")
    else:
        print("Aluno excluído com sucesso!\n")


def menu():
    while True:
        print("===== CRUD DE ALUNOS =====")
        print("1 - Cadastrar aluno")
        print("2 - Listar alunos")
        print("3 - Atualizar aluno")
        print("4 - Excluir aluno")
        print("5 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_aluno()
        elif opcao == "2":
            listar_aluno()
        elif opcao == "3":
            atualizar_aluno()
        elif opcao == "4":
            excluir_aluno()
        elif opcao == "5":
            print("Encerrando...")
            break
        else:
            print("Opção inválida.\n")


menu()

cursor.close()
conexao.close()