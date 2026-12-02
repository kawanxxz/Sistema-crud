"""Menu principal e loop de execução."""

from arquivo import carregar_acervo
from crud import (
    buscar_livros,
    cadastrar_livro,
    editar_livro,
    exibir_relatorios,
    excluir_livro,
    listar_livros,
    registrar_venda,
)


def main():
    """Carrega o acervo e mostra o menu até o usuário sair."""
    livros = carregar_acervo()

    if livros is None:
        print("Não foi possível carregar o acervo. Corrija o arquivo de dados antes de continuar.")
        return

    isbns = {livro["isbn"] for livro in livros}

    while True:
        print(
            "\n=== Sebo Encontro dos Rios ===\n"
            "1 - Cadastrar livro\n"
            "2 - Listar acervo\n"
            "3 - Buscar livro\n"
            "4 - Editar livro\n"
            "5 - Registrar venda\n"
            "6 - Excluir livro\n"
            "7 - Relatórios\n"
            "8 - Sair"
        )
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_livro(livros, isbns)
        elif opcao == "2":
            listar_livros(livros)
        elif opcao == "3":
            buscar_livros(livros)
        elif opcao == "4":
            editar_livro(livros, isbns)
        elif opcao == "5":
            registrar_venda(livros)
        elif opcao == "6":
            excluir_livro(livros, isbns)
        elif opcao == "7":
            exibir_relatorios(livros)
        elif opcao == "8":
            print("Até logo! Volte sempre ao Sebo Encontro dos Rios.")
            break
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()