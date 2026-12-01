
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


def buscar_livros_por_termo(livros, termo):
    """Busca livros pelo código ou por trecho do título."""
    termo = str(termo).strip().lower()
    return [
        livro for livro in livros
        if str(livro["codigo"]) == termo
        or termo in livro["titulo"].lower()
    ]


def cadastrar_livro_dados(livros, dados):
    """Cadastra um livro a partir de um dicionário de dados."""
    isbn = str(dados["isbn"]).strip()

    if not (isbn.isdigit() and len(isbn) == 13):
        raise ValueError("O ISBN deve ter 13 dígitos.")

    if any(livro["isbn"] == isbn for livro in livros):
        raise ValueError("Este ISBN já está cadastrado.")

    if dados["genero"] not in GENEROS:
        raise ValueError("Gênero inválido.")

    if dados["estado"] not in ESTADOS:
        raise ValueError("Estado de conservação inválido.")

    preco = float(dados["preco"])
    quantidade = int(dados["quantidade"])

    if preco <= 0:
        raise ValueError("O preço deve ser maior que zero.")

    if quantidade < 0:
        raise ValueError("A quantidade não pode ser negativa.")

    livro = {
        "codigo": proximo_codigo(livros),
        "titulo": str(dados["titulo"]).strip(),
        "autor": str(dados["autor"]).strip(),
        "isbn": isbn,
        "genero": dados["genero"],
        "estado": dados["estado"],
        "preco": preco,
        "quantidade": quantidade,
    }

    if not livro["titulo"] or not livro["autor"]:
        raise ValueError("Título e autor são obrigatórios.")

    livros.append(livro)
    salvar_acervo(livros)
    return livro


def editar_livro_dados(livros, codigo, dados):
    """Atualiza os dados de um livro identificado pelo código."""
    livro = buscar_por_codigo(livros, codigo)

    if livro is None:
        raise ValueError("Livro não encontrado.")

    atualizado = {**livro, **dados}
    isbn = str(atualizado["isbn"]).strip()

    if not (isbn.isdigit() and len(isbn) == 13):
        raise ValueError("O ISBN deve ter 13 dígitos.")

    if any(
        outro["isbn"] == isbn and outro["codigo"] != codigo
        for outro in livros
    ):
        raise ValueError("Este ISBN já está cadastrado.")

    if atualizado["genero"] not in GENEROS:
        raise ValueError("Gênero inválido.")

    if atualizado["estado"] not in ESTADOS:
        raise ValueError("Estado de conservação inválido.")

    preco = float(atualizado["preco"])
    quantidade = int(atualizado["quantidade"])
    titulo = str(atualizado["titulo"]).strip()
    autor = str(atualizado["autor"]).strip()

    if preco <= 0:
        raise ValueError("O preço deve ser maior que zero.")

    if quantidade < 0:
        raise ValueError("A quantidade não pode ser negativa.")

    if not titulo or not autor:
        raise ValueError("Título e autor são obrigatórios.")

    atualizado.update({
        "titulo": titulo,
        "autor": autor,
        "isbn": isbn,
        "preco": preco,
        "quantidade": quantidade,
    })

    livro.update(atualizado)
    salvar_acervo(livros)
    return livro


def registrar_venda_dados(livros, codigo, quantidade):
    """Registra uma venda e retorna os dados da operação."""
    livro = buscar_por_codigo(livros, codigo)

    if livro is None:
        raise ValueError("Livro não encontrado.")

    quantidade = int(quantidade)

    if quantidade < 1:
        raise ValueError("A quantidade vendida deve ser maior que zero.")

    if quantidade > livro["quantidade"]:
        raise ValueError(
            f"Estoque insuficiente. Há {livro['quantidade']} unidade(s)."
        )

    preco_unitario = (
        livro["preco"] * 0.8
        if livro["estado"] == "Regular"
        else livro["preco"]
    )

    total = preco_unitario * quantidade
    livro["quantidade"] -= quantidade
    salvar_acervo(livros)

    return {
        "livro": livro,
        "quantidade": quantidade,
        "preco_unitario": preco_unitario,
        "total": total,
    }


def excluir_livro_dados(livros, codigo):
    """Exclui um livro identificado pelo código."""
    livro = buscar_por_codigo(livros, codigo)

    if livro is None:
        raise ValueError("Livro não encontrado.")

    livros.remove(livro)
    salvar_acervo(livros)
    return livro


def gerar_relatorios(livros):
    """Retorna os dados dos relatórios do acervo."""
    baixo = [
        livro for livro in livros
        if livro["quantidade"] <= 2
    ]

    por_genero = {
        genero: sum(
            1 for livro in livros
            if livro["genero"] == genero
        )
        for genero in GENEROS
    }

    total = sum(
        livro["preco"] * livro["quantidade"]
        for livro in livros
    )

    return {
        "estoque_baixo": baixo,
        "por_genero": por_genero,
        "valor_total": total,
    }


def exibir_tabela(livros):
    """Mostra os livros em formato de tabela."""
    print(
        f"{'Código':<8}{'Título':<27}{'Autor':<22}"
        f"{'Gênero':<12}{'Preço':>10}{'Qtd':>6}"
    )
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
    """Cadastra um livro pelo terminal."""
    dados = {
        "titulo": ler_texto("Título"),
        "autor": ler_texto("Autor"),
        "isbn": ler_isbn(isbns),
        "genero": ler_opcao("Gênero", GENEROS),
        "estado": ler_opcao("Estado de conservação", ESTADOS),
        "preco": ler_preco("Preço (R$)"),
        "quantidade": ler_inteiro("Quantidade em estoque", 0),
    }

    livro = cadastrar_livro_dados(livros, dados)
    isbns.add(livro["isbn"])
    print(f"Livro cadastrado com o código {livro['codigo']}.")


def listar_livros(livros):
    """Mostra o acervo inteiro."""
    if not livros:
        print("O acervo está vazio.")
    else:
        exibir_tabela(livros)


def buscar_livros(livros):
    """Busca livros pelo terminal."""
    termo = ler_texto("Código ou trecho do título")
    encontrados = buscar_livros_por_termo(livros, termo)

    if encontrados:
        exibir_tabela(encontrados)
    else:
        print("Nenhum livro encontrado.")


def editar_livro(livros, isbns):
    """Edita um livro pelo terminal."""
    codigo = ler_inteiro("Código do livro")
    livro = buscar_por_codigo(livros, codigo)

    if livro is None:
        print("Livro não encontrado.")
        return

    dados = {
        "titulo": ler_texto("Título", livro["titulo"]),
        "autor": ler_texto("Autor", livro["autor"]),
        "isbn": ler_isbn(isbns, livro["isbn"]),
        "genero": ler_opcao("Gênero", GENEROS, livro["genero"]),
        "estado": ler_opcao(
            "Estado de conservação", ESTADOS, livro["estado"]
        ),
        "preco": ler_preco("Preço (R$)", livro["preco"]),
        "quantidade": ler_inteiro(
            "Quantidade em estoque", 0, livro["quantidade"]
        ),
    }

    isbn_antigo = livro["isbn"]
    atualizado = editar_livro_dados(livros, codigo, dados)

    isbns.discard(isbn_antigo)
    isbns.add(atualizado["isbn"])
    print("Livro atualizado.")


def registrar_venda(livros):
    """Registra uma venda pelo terminal."""
    codigo = ler_inteiro("Código do livro")
    quantidade = ler_inteiro("Quantidade vendida", 1)

    try:
        venda = registrar_venda_dados(livros, codigo, quantidade)
    except ValueError as erro:
        print(erro)
        return

    print(f"Venda registrada. Total: R$ {venda['total']:.2f}")


def excluir_livro(livros, isbns):
    """Remove um livro pelo terminal, após confirmação."""
    codigo = ler_inteiro("Código do livro")
    livro = buscar_por_codigo(livros, codigo)

    if livro is None:
        print("Livro não encontrado.")
        return

    confirmacao = input(
        f"Excluir '{livro['titulo']}'? (S/N): "
    ).strip().upper()

    if confirmacao != "S":
        print("Exclusão cancelada.")
        return

    excluido = excluir_livro_dados(livros, codigo)
    isbns.discard(excluido["isbn"])
    print("Livro excluído.")


def exibir_relatorios(livros):
    """Mostra os relatórios do acervo pelo terminal."""
    relatorios = gerar_relatorios(livros)

    print("\n(a) Estoque baixo (2 unidades ou menos)")
    if relatorios["estoque_baixo"]:
        exibir_tabela(relatorios["estoque_baixo"])
    else:
        print("Nenhum livro com estoque baixo.")

    print("\n(b) Títulos por gênero")
    for genero, quantidade in relatorios["por_genero"].items():
        print(f"{genero:<12}{quantidade:>4}")

    print(
        f"\n(c) Valor total do acervo: "
        f"R$ {relatorios['valor_total']:.2f}"
    )
