"""Funções de entrada com validação e formatação."""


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
        if texto:
            return texto
        print("Campo obrigatório.")


def ler_inteiro(mensagem, minimo=0, atual=None):
    """Pede um inteiro maior ou igual ao mínimo. Enter mantém o valor atual."""
    while True:
        texto = input(f"{mensagem}{_sufixo(atual)}: ").strip()
        if not texto and atual is not None:
            return atual
        try:
            numero = int(texto)
        except ValueError:
            print("Digite um número inteiro.")
            continue
        if numero >= minimo:
            return numero
        print(f"O valor mínimo é {minimo}.")


def ler_preco(mensagem, atual=None):
    """Pede um preço maior que zero. Enter mantém o valor atual."""
    while True:
        texto = input(f"{mensagem}{_sufixo(atual)}: ").strip()
        if not texto and atual is not None:
            return atual
        try:
            preco = float(texto.replace(",", "."))
        except ValueError:
            print("Digite um preço válido.")
            continue
        if preco > 0:
            return preco
        print("O preço deve ser maior que zero.")


def ler_opcao(mensagem, opcoes, atual=None):
    """Pede uma das opções aceitas, sem diferenciar maiúsculas."""
    while True:
        texto = input(f"{mensagem} ({', '.join(opcoes)}){_sufixo(atual)}: ").strip()
        if not texto and atual is not None:
            return atual
        for opcao in opcoes:
            if texto.lower() == opcao.lower():
                return opcao
        print("Opção inválida.")


def ler_isbn(isbns, atual=None):
    """Pede um ISBN de 13 dígitos que ainda não esteja cadastrado."""
    while True:
        isbn = input(f"ISBN (13 dígitos){_sufixo(atual)}: ").strip()
        if not isbn and atual is not None:
            return atual
        if not (isbn.isdigit() and len(isbn) == 13):
            print("O ISBN deve ter 13 dígitos.")
        elif isbn in isbns and isbn != atual:
            print("Este ISBN já está cadastrado.")
        else:
            return isbn


def truncar_titulo(titulo, limite=25):
    """Corta títulos longos e termina com reticências."""
    # Reserva 3 caracteres para "...", então o resultado nunca passa do limite.
    if len(titulo) > limite:
        return titulo[:limite - 3] + "..."
    return titulo