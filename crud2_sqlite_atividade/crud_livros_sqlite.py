import sqlite3

conexao = sqlite3.connect("biblioteca.db")
cursor = conexao.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS livros (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo TEXT NOT NULL,
    autor TEXT NOT NULL,
    ano_publicacao DATE NOT NULL
)
""")
conexao.commit()

def cadastrar_livro():
    print("\n==== CADASTRAR LIVRO ====")
    titulo = input("Nome do livro: ")
    autor = input("Autor do livro: ")
    ano_publicacao = input("Ano de Publicação: ")

    cursor.execute(
        "INSERT INTO livros (titulo, autor, ano_publicacao) VALUES (?,?,?)",
        (titulo, autor, ano_publicacao)
    )
    conexao.commit()
    print("Livro cadastrado com sucesso! \n")

def listar_livros():
    print("\n ==== LISTA DE LIVROS ====")
    cursor.execute("SELECT * FROM livros")
    livros = cursor.fetchall()

    if len(livros) == 0:
        print("Nenhum livro cadastrado. \n")
    else:
        for livro in livros:
            print(f"ID: {livro[0]}")
            print(f"Titulo: {livro[1]}")
            print(f"Autor: {livro[2]}")
            print(f"Ano de Publicação: {livro[3]}")
            print("-" * 30)
        print()

def atualizar_livro():
    print("\n==== ATUALIZAR LIVRO =====")
    id_livro = int(input("ID do livro: "))
    titulo = input("Novo titulo: ")
    autor = input("Novo autor: ")
    ano_publicacao = input("Novo ano de publicação: ")
    
    cursor.execute(
        "UPDATE livros SET titulo = ?, autor = ?, ano_publicacao = ? WHERE id = ?",
        (titulo, autor, ano_publicacao, id_livro)
    )
    conexao.commit()

    if cursor.rowcount == 0:
        print("Livro não encontrado. \n")
    else:
        print("Livro atualizado com sucesso! \n")

def excluir_livro():
    print("\n ==== EXCLUIR LIVRO ====")
    id_livro = int(input("ID do livro: "))

    cursor.execute("DELETE FROM livros WHERE id = ?", (id_livro,))
    conexao.commit()

    if cursor.rowcount == 0:
        print("Livro não encontrado. \n")
    else: 
        print("Livro excluído com sucesso! \n")

def menu():
    while True:
        print("====== CRUD DE LIVROS ======")
        print("1 - Cadastrar livro")
        print("2 - Listar livros")
        print("3 - Atualizar livro")
        print("4 - Excluir livro")
        print("5 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_livro()
        elif opcao == "2":
            listar_livros()
        elif opcao == "3":
            atualizar_livro()
        elif opcao == "4":
            excluir_livro()
        elif opcao == "5":
            print("Encerrando... ")
            break
        else: 
            print("Opção inválida. \n")

menu()

cursor.close()
conexao.close()