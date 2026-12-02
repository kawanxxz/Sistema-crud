# Sistema CRUD — Sebo Encontro dos Rios

O **Sebo Encontro dos Rios** é um sistema de gerenciamento de acervo de livros usados, desenvolvido em Python para auxiliar Seu Raimundo, proprietário de um sebo localizado em Teresina, no controle de seus livros.

A aplicação permite cadastrar, listar, buscar, editar e excluir livros, registrar vendas e consultar relatórios do acervo. Os dados são armazenados em um arquivo JSON, garantindo sua persistência entre as execuções do sistema.

O projeto possui duas interfaces: uma executada pelo terminal e outra interface visual desenvolvida com Streamlit. Ambas utilizam as mesmas funções de gerenciamento e o mesmo arquivo de dados.

## Integrantes

- **Integrante 1:** Artur Oliveira Santos Pereira
- **Integrante 2:** Kawan Arruda Amorim

## Funcionalidades

- **Cadastro de livros:** registra título, autor, ISBN, gênero, estado de conservação, preço e quantidade em estoque.
- **Listagem do acervo:** apresenta os livros cadastrados em formato de tabela.
- **Busca de livros:** permite localizar registros pelo código ou por trechos do título.
- **Edição de livros:** permite atualizar os dados de um livro, mantendo os valores atuais quando nenhum novo valor é informado na interface de terminal.
- **Registro de vendas:** registra a quantidade vendida, atualiza o estoque e aplica 20% de desconto para livros em estado de conservação Regular.
- **Exclusão de livros:** remove registros mediante confirmação.
- **Relatórios:** apresenta livros com estoque baixo (duas unidades ou menos), quantidade de títulos por gênero e valor total do acervo.
- **Persistência de dados:** salva as alterações no arquivo JSON.

## Tecnologias utilizadas

- Python
- Streamlit
- JSON
- Git e GitHub

## Estrutura do projeto

```text
Sistema-crud/
├── dados/
│   └── acervo.json
├── .vscode/
│   └── settings.json
├── arquivo.py
├── crud.py
├── dados.py
├── main.py
├── app.py
├── utils.py
├── requirements.txt
├── .gitignore
└── README.md
```

### Descrição dos arquivos

| Arquivo | Responsabilidade |
|---|---|
| `main.py` | Menu principal e execução do sistema pelo terminal. |
| `crud.py` | Operações CRUD, regras de negócio e relatórios. |
| `utils.py` | Funções auxiliares, entradas e validações. |
| `arquivo.py` | Leitura e gravação dos dados em JSON. |
| `dados.py` | Constantes de gêneros e estados de conservação. |
| `app.py` | Interface visual desenvolvida com Streamlit. |
| `dados/acervo.json` | Arquivo que armazena os livros cadastrados. |
| `requirements.txt` | Dependências necessárias para o projeto. |

## Instalação

É necessário ter o Python instalado na máquina.

**1. Clone o repositório:**

```bash
git clone [URL_DO_REPOSITORIO]
```

**2. Entre na pasta do projeto:**

```bash
cd Sistema-crud
```

**3. Crie um ambiente virtual:**

No Windows:

```powershell
python -m venv .venv
```

**4. Ative o ambiente virtual:**

No Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

**5. Instale as dependências:**

```bash
pip install -r requirements.txt
```

## Como executar

O sistema pode ser executado de duas maneiras independentes.

### 1. Interface de terminal

Para iniciar a versão original pelo terminal:

```bash
python main.py
```

O menu principal apresenta as operações disponíveis e permite navegar pelo sistema até selecionar a opção de saída.

### 2. Interface visual com Streamlit

Para iniciar a interface web:

```bash
python -m streamlit run app.py
```

Após a inicialização, o Streamlit disponibiliza o endereço local da aplicação no navegador.

## Armazenamento dos dados

Os registros dos livros são armazenados em `dados/acervo.json`, utilizando o formato JSON.

As operações de cadastro, edição, venda e exclusão atualizam o arquivo, permitindo que os dados permaneçam disponíveis mesmo depois que o programa é encerrado.

As duas interfaces compartilham o mesmo arquivo de armazenamento e as mesmas regras de negócio.

---

**Trabalho Final — Programação I: Python**

Curso de Engenharia de Software — Centro Universitário Santo Agostinho (UNIFSA).