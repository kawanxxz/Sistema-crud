
import streamlit as st

from arquivo import carregar_acervo
from dados import ESTADOS, GENEROS
from crud import (
    gerar_relatorios,
    buscar_livros_por_termo,
    cadastrar_livro_dados,
    editar_livro_dados,
    registrar_venda_dados,
    excluir_livro_dados,
)


st.set_page_config(
    page_title="Sebo Encontro dos Rios",
    page_icon="📚",
    layout="wide",
)


def dashboard():
    """Exibe os indicadores gerais do acervo."""
    st.title("Dashboard")
    st.write("Visão geral do Sebo Encontro dos Rios.")

    livros = carregar_acervo()

    if livros is None:
        st.error("Não foi possível carregar o acervo.")
        return

    relatorios = gerar_relatorios(livros)

    total_livros = len(livros)
    total_exemplares = sum(
        livro["quantidade"] for livro in livros
    )
    estoque_baixo = len(relatorios["estoque_baixo"])
    valor_total = relatorios["valor_total"]

    coluna1, coluna2, coluna3, coluna4 = st.columns(4)

    coluna1.metric("Títulos cadastrados", total_livros)
    coluna2.metric("Exemplares em estoque", total_exemplares)
    coluna3.metric("Estoque baixo", estoque_baixo)
    coluna4.metric(
        "Valor do acervo",
        f"R$ {valor_total:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."),
    )

    st.subheader("Livros com estoque baixo")

    if estoque_baixo:
        st.dataframe(
            [
                {
                    "Código": livro["codigo"],
                    "Título": livro["titulo"],
                    "Autor": livro["autor"],
                    "Quantidade": livro["quantidade"],
                }
                for livro in relatorios["estoque_baixo"]
            ],
            use_container_width=True,
            hide_index=True,
        )
    else:
        st.success("Não existem livros com estoque baixo.")


def pagina_acervo():
    """Exibe e permite buscar livros no acervo."""
    st.title("Acervo")

    livros = carregar_acervo()

    if livros is None:
        st.error("Não foi possível carregar o acervo.")
        return

    if not livros:
        st.info("O acervo está vazio.")
        return

    termo = st.text_input(
        "Buscar por código ou título",
        placeholder="Digite o código ou parte do título...",
    )

    encontrados = (
        buscar_livros_por_termo(livros, termo)
        if termo.strip()
        else livros
    )

    st.write(f"Livros encontrados: {len(encontrados)}")

    if encontrados:
        st.dataframe(
            [
                {
                    "Código": livro["codigo"],
                    "Título": livro["titulo"],
                    "Autor": livro["autor"],
                    "ISBN": livro["isbn"],
                    "Gênero": livro["genero"],
                    "Estado": livro["estado"],
                    "Preço": f"R$ {livro['preco']:.2f}",
                    "Quantidade": livro["quantidade"],
                }
                for livro in encontrados
            ],
            use_container_width=True,
            hide_index=True,
        )
    else:
        st.warning("Nenhum livro encontrado.")


def pagina_cadastrar_livro():
    """Exibe o formulário de cadastro de livros."""
    st.title("Cadastrar livro")

    with st.form("form_cadastro_livro"):
        titulo = st.text_input("Título")
        autor = st.text_input("Autor")
        isbn = st.text_input("ISBN")
        genero = st.selectbox("Gênero", GENEROS)
        estado = st.selectbox("Estado de conservação", ESTADOS)
        preco = st.number_input("Preço (R$)", min_value=0.01, step=0.01)
        quantidade = st.number_input(
            "Quantidade em estoque",
            min_value=0,
            step=1,
        )

        enviado = st.form_submit_button("Cadastrar livro")

    if enviado:
        livros = carregar_acervo()

        if livros is None:
            st.error("Não foi possível carregar o acervo.")
            return

        dados = {
            "titulo": titulo,
            "autor": autor,
            "isbn": isbn,
            "genero": genero,
            "estado": estado,
            "preco": preco,
            "quantidade": quantidade,
        }

        try:
            livro = cadastrar_livro_dados(livros, dados)
            st.success(
                f"Livro '{livro['titulo']}' cadastrado com sucesso. "
                f"Código: {livro['codigo']}."
            )
        except ValueError as erro:
            st.error(str(erro))


def pagina_editar_livro():
    """Exibe o formulário de edição de livros."""
    st.title("Editar livro")

    livros = carregar_acervo()

    if livros is None:
        st.error("Não foi possível carregar o acervo.")
        return

    if not livros:
        st.info("O acervo está vazio.")
        return

    codigos = [livro["codigo"] for livro in livros]

    codigo = st.selectbox(
        "Selecione o código do livro",
        codigos,
    )

    livro = next(
        livro for livro in livros
        if livro["codigo"] == codigo
    )

    st.write(f"Editando: **{livro['titulo']}**")

    with st.form("form_editar_livro"):
        titulo = st.text_input("Título", value=livro["titulo"])
        autor = st.text_input("Autor", value=livro["autor"])
        isbn = st.text_input("ISBN", value=livro["isbn"])

        genero = st.selectbox(
            "Gênero",
            GENEROS,
            index=GENEROS.index(livro["genero"]),
        )

        estado = st.selectbox(
            "Estado de conservação",
            ESTADOS,
            index=ESTADOS.index(livro["estado"]),
        )

        preco = st.number_input(
            "Preço (R$)",
            min_value=0.01,
            value=float(livro["preco"]),
            step=0.01,
        )

        quantidade = st.number_input(
            "Quantidade em estoque",
            min_value=0,
            value=int(livro["quantidade"]),
            step=1,
        )

        enviado = st.form_submit_button("Salvar alterações")

    if enviado:
        dados = {
            "titulo": titulo,
            "autor": autor,
            "isbn": isbn,
            "genero": genero,
            "estado": estado,
            "preco": preco,
            "quantidade": quantidade,
        }

        try:
            atualizado = editar_livro_dados(
                livros,
                codigo,
                dados,
            )

            st.success(
                f"Livro '{atualizado['titulo']}' atualizado com sucesso."
            )
        except ValueError as erro:
            st.error(str(erro))


def pagina_registrar_venda():
    """Exibe o formulário de registro de vendas."""
    st.title("Registrar venda")

    livros = carregar_acervo()

    if livros is None:
        st.error("Não foi possível carregar o acervo.")
        return

    disponiveis = [
        livro for livro in livros
        if livro["quantidade"] > 0
    ]

    if not disponiveis:
        st.info("Não existem livros disponíveis em estoque.")
        return

    codigos = [livro["codigo"] for livro in disponiveis]

    codigo = st.selectbox(
        "Selecione o livro",
        codigos,
        format_func=lambda codigo: next(
            livro["titulo"]
            for livro in disponiveis
            if livro["codigo"] == codigo
        ),
    )

    livro = next(
        livro for livro in disponiveis
        if livro["codigo"] == codigo
    )

    st.write(f"**Preço unitário:** R$ {livro['preco']:.2f}")
    st.write(f"**Estoque disponível:** {livro['quantidade']}")

    quantidade = st.number_input(
        "Quantidade vendida",
        min_value=1,
        max_value=livro["quantidade"],
        step=1,
    )

    if st.button("Registrar venda"):
        try:
            venda = registrar_venda_dados(
                livros,
                codigo,
                quantidade,
            )

            st.success("Venda registrada com sucesso.")
            st.write(f"**Livro:** {venda['livro']['titulo']}")
            st.write(f"**Quantidade:** {venda['quantidade']}")
            st.write(
                f"**Preço unitário:** R$ {venda['preco_unitario']:.2f}"
            )
            st.write(f"**Total:** R$ {venda['total']:.2f}")

        except ValueError as erro:
            st.error(str(erro))


def pagina_excluir_livro():
    """Exibe a opção de exclusão de livros."""
    st.title("Excluir livro")

    livros = carregar_acervo()

    if livros is None:
        st.error("Não foi possível carregar o acervo.")
        return

    if not livros:
        st.info("O acervo está vazio.")
        return

    codigos = [livro["codigo"] for livro in livros]

    codigo = st.selectbox(
        "Selecione o livro",
        codigos,
        format_func=lambda codigo: next(
            livro["titulo"]
            for livro in livros
            if livro["codigo"] == codigo
        ),
    )

    livro = next(
        livro for livro in livros
        if livro["codigo"] == codigo
    )

    st.warning(
        f"Você está prestes a excluir o livro '{livro['titulo']}'."
    )

    confirmacao = st.checkbox("Confirmo que desejo excluir este livro.")

    if st.button("Excluir livro", disabled=not confirmacao):
        try:
            excluido = excluir_livro_dados(livros, codigo)
            st.success(
                f"Livro '{excluido['titulo']}' excluído com sucesso."
            )
        except ValueError as erro:
            st.error(str(erro))


def pagina_relatorios():
    """Exibe os relatórios gerais do acervo."""
    st.title("Relatórios")

    livros = carregar_acervo()

    if livros is None:
        st.error("Não foi possível carregar o acervo.")
        return

    relatorios = gerar_relatorios(livros)

    st.subheader("Estoque baixo")

    if relatorios["estoque_baixo"]:
        st.dataframe(
            [
                {
                    "Código": livro["codigo"],
                    "Título": livro["titulo"],
                    "Autor": livro["autor"],
                    "Quantidade": livro["quantidade"],
                }
                for livro in relatorios["estoque_baixo"]
            ],
            use_container_width=True,
            hide_index=True,
        )
    else:
        st.success("Não existem livros com estoque baixo.")

    st.subheader("Quantidade de títulos por gênero")

    st.bar_chart(relatorios["por_genero"])

    st.subheader("Valor total do acervo")

    st.metric(
        "Valor em estoque",
        f"R$ {relatorios['valor_total']:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."),
    )


def main():
    """Controla a navegação da aplicação."""
    st.sidebar.title("Sebo Encontro dos Rios")

    pagina = st.sidebar.radio(
        "Navegação",
        [
            "Dashboard",
            "Acervo",
            "Cadastrar livro",
            "Editar livro",
            "Registrar venda",
            "Excluir livro",
            "Relatórios",
        ],
    )

    if pagina == "Dashboard":
        dashboard()
    elif pagina == "Acervo":
        pagina_acervo()
    elif pagina == "Cadastrar livro":
        pagina_cadastrar_livro()
    elif pagina == "Editar livro":
        pagina_editar_livro()
    elif pagina == "Registrar venda":
        pagina_registrar_venda()
    elif pagina == "Excluir livro":
        pagina_excluir_livro()
    elif pagina == "Relatórios":
        pagina_relatorios()


if __name__ == "__main__":
    main()
