"""Operações CRUD e relatórios sobre o acervo."""

from arquivo import salvar_acervo
from dados import ESTADOS, GENEROS
from utils import (
    ler_inteiro,
    ler_isbn,
    ler_opcao,
    ler_preco,
    ler_texto,
    truncar_titulo,
)


def proximo_codigo(livros):
    """Retorna o maior código existente mais um."""
    return max((livro["codigo"] for livro in livros), default=0) + 1


def buscar_por_codigo(livros, codigo):
    """Retorna o livro com o código informado, ou None."""
    for livro in livros:
        if livro["codigo"] == codigo:
            return livro
    return None


def exibir_tabela(livros):
    """Mostra os livros em formato de tabela."""
    print(f"{'Código':<8}{'Título':<27}{'Autor':<22}{'Gênero':<12}{'Preço':>10}{'Qtd':>6}")
    print("-" * 85)
    for livro in livros:
        preco = f"R$ {livro['preco']:.2f}"
        print(
            f"{livro['codigo']:<8}"
            f"{truncar_titulo(livro['titulo']):<27}"
            f"{livro['autor']:<22}"
            f"{livro['genero']:<12}"
            f"{preco:>10}"
            f"{livro['quantidade']:>6}"
        )


def cadastrar_livro(livros, isbns):
    """Cadastra um livro novo e salva o acervo."""
    livro = {
        "codigo": proximo_codigo(livros),
        "titulo": ler_texto("Título"),
        "autor": ler_texto("Autor"),
        "isbn": ler_isbn(isbns),
        "genero": ler_opcao("Gênero", GENEROS),
        "estado": ler_opcao("Estado de conservação", ESTADOS),
        "preco": ler_preco("Preço (R$)"),
        "quantidade": ler_inteiro("Quantidade em estoque", 0),
    }
    livros.append(livro)
    isbns.add(livro["isbn"])
    salvar_acervo(livros)
    print(f"Livro cadastrado com o código {livro['codigo']}.")


def listar_livros(livros):
    """Mostra o acervo inteiro."""
    if not livros:
        print("O acervo está vazio.")
    else:
        exibir_tabela(livros)


def buscar_livros(livros):
    """Busca livros pelo código ou por trecho do título."""
    termo = ler_texto("Código ou trecho do título")
    encontrados = [
        livro for livro in livros
        if str(livro["codigo"]) == termo or termo.lower() in livro["titulo"].lower()
    ]
    if encontrados:
        exibir_tabela(encontrados)
    else:
        print("Nenhum livro encontrado.")


def editar_livro(livros, isbns):
    """Edita um livro. Enter mantém cada valor atual."""
    livro = buscar_por_codigo(livros, ler_inteiro("Código do livro"))
    if livro is None:
        print("Livro não encontrado.")
        return

    isbn_antigo = livro["isbn"]
    livro["titulo"] = ler_texto("Título", livro["titulo"])
    livro["autor"] = ler_texto("Autor", livro["autor"])
    livro["isbn"] = ler_isbn(isbns, livro["isbn"])
    livro["genero"] = ler_opcao("Gênero", GENEROS, livro["genero"])
    livro["estado"] = ler_opcao("Estado de conservação", ESTADOS, livro["estado"])
    livro["preco"] = ler_preco("Preço (R$)", livro["preco"])
    livro["quantidade"] = ler_inteiro("Quantidade em estoque", 0, livro["quantidade"])

    isbns.discard(isbn_antigo)
    isbns.add(livro["isbn"])
    salvar_acervo(livros)
    print("Livro atualizado.")


def registrar_venda(livros):
    """Registra uma venda, com 20% de desconto para estado Regular."""
    livro = buscar_por_codigo(livros, ler_inteiro("Código do livro"))
    if livro is None:
        print("Livro não encontrado.")
        return

    quantidade = ler_inteiro("Quantidade vendida", 1)
    if quantidade > livro["quantidade"]:
        print(f"Estoque insuficiente. Há {livro['quantidade']} unidade(s).")
        return

    preco = livro["preco"] * 0.8 if livro["estado"] == "Regular" else livro["preco"]
    total = preco * quantidade
    livro["quantidade"] -= quantidade
    salvar_acervo(livros)
    print(f"Venda registrada. Total: R$ {total:.2f}")


def excluir_livro(livros, isbns):
    """Remove um livro depois de confirmar."""
    livro = buscar_por_codigo(livros, ler_inteiro("Código do livro"))
    if livro is None:
        print("Livro não encontrado.")
        return

    confirmacao = input(f"Excluir '{livro['titulo']}'? (S/N): ").strip().upper()
    if confirmacao != "S":
        print("Exclusão cancelada.")
        return

    livros.remove(livro)
    isbns.discard(livro["isbn"])
    salvar_acervo(livros)
    print("Livro excluído.")


def exibir_relatorios(livros):
    """Mostra o estoque baixo, a contagem por gênero e o valor total do acervo."""
    baixo = [livro for livro in livros if livro["quantidade"] <= 2]
    print("\n(a) Estoque baixo (2 unidades ou menos)")
    if baixo:
        exibir_tabela(baixo)
    else:
        print("Nenhum livro com estoque baixo.")

    print("\n(b) Títulos por gênero")
    por_genero = {
        genero: sum(1 for livro in livros if livro["genero"] == genero)
        for genero in GENEROS
    }
    for genero, quantidade in por_genero.items():
        print(f"{genero:<12}{quantidade:>4}")

    total = sum(livro["preco"] * livro["quantidade"] for livro in livros)
    print(f"\n(c) Valor total do acervo: R$ {total:.2f}")