import sqlite3

# cria/abre o arquivo loja.db na mesma pasta do projeto
conexao = sqlite3.connect("loja.db")
cursor = conexao.cursor()

# cria a tabela, se ela ainda não existir
cursor.execute("""
CREATE TABLE IF NOT EXISTS produtos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    preco REAL NOT NULL,
    quantidade INTEGER NOT NULL
)
""")
conexao.commit()


def cadastrar_produto():
    print("\n--- CADASTRAR PRODUTO ---")
    nome = input("Nome do produto: ")
    preco = float(input("Preço: "))
    quantidade = int(input("Quantidade: "))

    cursor.execute(
        "INSERT INTO produtos (nome, preco, quantidade) VALUES (?, ?, ?)",
        (nome, preco, quantidade)
    )
    conexao.commit()
    print("Produto cadastrado com sucesso!\n")


def listar_produtos():
    print("\n--- LISTA DE PRODUTOS ---")
    cursor.execute("SELECT * FROM produtos")
    produtos = cursor.fetchall()

    if len(produtos) == 0:
        print("Nenhum produto cadastrado.\n")
    else:
        for produto in produtos:
            print(f"ID: {produto[0]}")
            print(f"Nome: {produto[1]}")
            print(f"Preço: R$ {produto[2]:.2f}")
            print(f"Quantidade: {produto[3]}")
            print("-" * 30)
        print()


def atualizar_produto():
    print("\n--- ATUALIZAR PRODUTO ---")
    id_produto = int(input("ID do produto: "))
    nome = input("Novo nome: ")
    preco = float(input("Novo preço: "))
    quantidade = int(input("Nova quantidade: "))

    cursor.execute(
        "UPDATE produtos SET nome = ?, preco = ?, quantidade = ? WHERE id = ?",
        (nome, preco, quantidade, id_produto)
    )
    conexao.commit()

    if cursor.rowcount == 0:
        print("Produto não encontrado.\n")
    else:
        print("Produto atualizado com sucesso!\n")


def excluir_produto():
    print("\n--- EXCLUIR PRODUTO ---")
    id_produto = int(input("ID do produto: "))

    cursor.execute("DELETE FROM produtos WHERE id = ?", (id_produto,))
    conexao.commit()

    if cursor.rowcount == 0:
        print("Produto não encontrado.\n")
    else:
        print("Produto excluído com sucesso!\n")


def menu():
    while True:
        print("===== CRUD DE PRODUTOS =====")
        print("1 - Cadastrar produto")
        print("2 - Listar produtos")
        print("3 - Atualizar produto")
        print("4 - Excluir produto")
        print("5 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_produto()
        elif opcao == "2":
            listar_produtos()
        elif opcao == "3":
            atualizar_produto()
        elif opcao == "4":
            excluir_produto()
        elif opcao == "5":
            print("Encerrando...")
            break
        else:
            print("Opção inválida.\n")


menu()

cursor.close()
conexao.close()