# Bot Process Automation Python

[Repo Size](https://img.shields.io/github/repo-size/Domisnnet/Bot-Process-Automation-Python?style=flat&label=REPO%20SIZE&labelColor=2d333b&color=0969da)
[Last Commit](https://img.shields.io/github/last-commit/Domisnnet/Bot-Process-Automation-Python?style=flat&label=LAST%20COMMIT&labelColor=2d333b&color=0969da)
[Language](https://img.shields.io/github/languages/top/Domisnnet/Bot-Process-Automation-Python?style=flat&label=LANGUAGE&labelColor=2d333b&color=0969da)

> Automacao de Processos por Bots em Python — Bot que faz login e cadastra produtos automaticamente a partir de um arquivo CSV.

## Sobre o Projeto

Este projeto e um bot de automacao que simula a acao de um usuario real: abre o navegador, faz login no sistema, le uma base de produtos em CSV e cadastra cada produto, um por um, sem intervencao manual.

Criado durante o Intensivao de Python da Hashtag Treinamentos, como estudo de RPA (Robotic Process Automation) com Python.

## O que o Bot faz

1. Abre o navegador e acessa a tela de login
2. Faz login com e-mail e senha informados na execucao
3. Le o arquivo `produtos.csv` com Pandas
4. Cadastra cada produto: codigo, marca, tipo, categoria, preco, custo e observacao
5. Repete o processo ate o fim da tabela

## Tecnologias

- Python
- PyAutoGUI — automacao de mouse e teclado
- Pandas — leitura e manipulacao do CSV

## Como Rodar

### 1. Instalar as dependencias

```bash
pip install -r requirements.txt
```

### 2. Descobrir as coordenadas da sua tela (se necessario)

As coordenadas em `main.py` foram ajustadas para uma tela especifica. Se a sua tela for diferente, rode:

```bash
python get_position.py
```

Mova o mouse ate o campo desejado, anote os valores de `x` e `y` e atualize em `main.py`.

### 3. Executar o bot

```bash
python main.py
```

Digite seu e-mail e senha quando solicitado. Nenhuma credencial fica salva no codigo.

> **Seguranca:** nunca coloque e-mail ou senha direto no codigo. O bot pede os dados na execucao via `input()`.

## Estrutura do Projeto

```
Bot-Process-Automation-Python/
├── main.py            # Bot principal: login + cadastro de produtos
├── get_position.py    # Utilitario para descobrir coordenadas do mouse
├── produtos.csv       # Base de produtos para cadastrar
├── requirements.txt   # Dependencias do projeto
└── README.md
```

## Autor

**DomisDev / Domisnnet**
