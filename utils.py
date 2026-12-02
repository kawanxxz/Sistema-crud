
"""Funções de entrada com validação e formatação."""


def validar_texto(texto):
    """Valida um texto não vazio."""
    texto = str(texto).strip()

    if not texto:
        raise ValueError("Campo obrigatório.")

    return texto


def validar_inteiro(valor, minimo=0):
    """Valida um inteiro maior ou igual ao mínimo."""
    try:
        numero = int(valor)
    except (ValueError, TypeError):
        raise ValueError("Digite um número inteiro.") from None

    if isinstance(valor, float) and not valor.is_integer():
        raise ValueError("Digite um número inteiro.")

    if numero < minimo:
        raise ValueError(f"O valor mínimo é {minimo}.")

    return numero


def validar_preco(valor):
    """Valida um preço maior que zero."""
    try:
        preco = float(str(valor).replace(",", "."))
    except (ValueError, TypeError):
        raise ValueError("Digite um preço válido.") from None

    if preco <= 0:
        raise ValueError("O preço deve ser maior que zero.")

    return preco


def validar_opcao(valor, opcoes):
    """Valida uma opção sem diferenciar maiúsculas."""
    valor = str(valor).strip()

    for opcao in opcoes:
        if valor.lower() == opcao.lower():
            return opcao

    raise ValueError("Opção inválida.")


def validar_isbn(isbn, isbns, atual=None):
    """Valida um ISBN de 13 dígitos ainda não cadastrado."""
    isbn = str(isbn).strip()

    if not (isbn.isdigit() and len(isbn) == 13):
        raise ValueError("O ISBN deve ter 13 dígitos.")

    if isbn in isbns and isbn != atual:
        raise ValueError("Este ISBN já está cadastrado.")

    return isbn


def _sufixo(atual):
    """Monta o texto com o valor atual entre colchetes, se houver."""
    return f" [{atual}]" if atual is not None else ""


def ler_texto(mensagem, atual=None):
    """Pede um texto não vazio. Enter mantém o valor atual."""
    while True:
        texto = input(f"{mensagem}{_sufixo(atual)}: ").strip()
        # Enter sem digitar nada, em edição, mantém o valor que já existia.
        if not texto and atual is not None:
            return atual
        try:
            return validar_texto(texto)
        except ValueError as erro:
            print(erro)


def ler_inteiro(mensagem, minimo=0, atual=None):
    """Pede um inteiro maior ou igual ao mínimo. Enter mantém o valor atual."""
    while True:
        texto = input(f"{mensagem}{_sufixo(atual)}: ").strip()
        if not texto and atual is not None:
            return atual
        try:
            return validar_inteiro(texto, minimo)
        except ValueError as erro:
            print(erro)


def ler_preco(mensagem, atual=None):
    """Pede um preço maior que zero. Enter mantém o valor atual."""
    while True:
        texto = input(f"{mensagem}{_sufixo(atual)}: ").strip()
        if not texto and atual is not None:
            return atual
        try:
            return validar_preco(texto)
        except ValueError as erro:
            print(erro)


def ler_opcao(mensagem, opcoes, atual=None):
    """Pede uma das opções aceitas, sem diferenciar maiúsculas."""
    while True:
        texto = input(f"{mensagem} ({', '.join(opcoes)}){_sufixo(atual)}: ").strip()
        if not texto and atual is not None:
            return atual
        try:
            return validar_opcao(texto, opcoes)
        except ValueError as erro:
            print(erro)


def ler_isbn(isbns, atual=None):
    """Pede um ISBN de 13 dígitos que ainda não esteja cadastrado."""
    while True:
        isbn = input(f"ISBN (13 dígitos){_sufixo(atual)}: ").strip()
        if not isbn and atual is not None:
            return atual
        try:
            return validar_isbn(isbn, isbns, atual)
        except ValueError as erro:
            print(erro)


def truncar_titulo(titulo, limite=25):
    """Corta títulos longos e termina com reticências."""
    # Reserva 3 caracteres para "...", então o resultado nunca passa do limite.
    if len(titulo) > limite:
        return titulo[:limite - 3] + "..."
    return titulo
