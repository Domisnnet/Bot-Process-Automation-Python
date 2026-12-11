![Repo Size](https://img.shields.io/github/repo-size/Domisnnet/Bot-Process-Automation-Python?style=flat&label=REPO%20SIZE&labelColor=2d333b&color=0969da)
![Stars](https://img.shields.io/github/stars/Domisnnet/Bot-Process-Automation-Python?style=flat&label=STARS&labelColor=2d333b&color=0969da)
![Last Commit](https://img.shields.io/github/last-commit/Domisnnet/Bot-Process-Automation-Python?style=flat&label=LAST%20COMMIT&labelColor=2d333b&color=2ea44f)
![Version](https://img.shields.io/github/package-json/v/Domisnnet/Bot-Process-Automation-Python?style=flat&label=VERSION&labelColor=2d333b&color=0969da&logo=python&logoColor=white)


<h2 id="sobre-o-projeto">1. 🤖 Bot Process Automation - RPA Python 🔗</h2>


![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![PyAutoGUI](https://img.shields.io/badge/PyAutoGUI-3776AB?style=flat-square&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![Licença MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)
![Imagem Dashboard](src/assets/images/dashboard.png)

> Bem-vindo ao repositório Oficial do **Bot Process Automation**! Automação de Processos por Bots em `Python` — Bot que faz login e cadastra produtos automaticamente a partir de um arquivo CSV.
>
> Este projeto é um bot de automação que simula a ação de um usuário real: abre o navegador, faz login no sistema, lê uma base de produtos em CSV e cadastra cada produto , um por um , sem intervenção manual.
>
> Criado durante o Intensivão de Python da Hashtag Treinamentos, como estudo de RPA (Robotic Process Automation) com Python.


---

<h2>📚 Tabela de Conteúdo:</h2>

| 💻 O Projeto | 🛠 Técnico | 🤝 Comunidade |
| :-----------: | :-------: | :------------: |
| [![1. Sobre](https://img.shields.io/badge/1%20-%20Sobre-4CAF50)](#sobre-o-projeto) | [![5. Destaques](https://img.shields.io/badge/5%20-%20Destaques-607D8B)](#destaques-tecnicos) | [![9. Código](https://img.shields.io/badge/9%20-%20Código-795548)](#codigo-fonte) |
| [![2. Techs](https://img.shields.io/badge/2%20-%20Techs-2196F3)](#tecnologias-utilizadas) | [![6. Como Funciona](https://img.shields.io/badge/6%20-%20Como%20Funciona-009688)](#como-funciona) | [![10. Créditos](https://img.shields.io/badge/10%20-%20Créditos-607D8B)](#creditos) |
| [![3. Acessar](https://img.shields.io/badge/3%20-%20Acessar-FF9800)](#como-acessar) | [![7. Contribuir](https://img.shields.io/badge/7%20-%20Contribuir-3F51B5)](#como-contribuir) | [![11. Licença](https://img.shields.io/badge/11%20-%20Licença-E91E63)](#licenca) |
| [![4. Funcionalidades](https://img.shields.io/badge/4%20-%20Funcionalidades-9C27B0)](#funcionalidades) | [![8. FAQ](https://img.shields.io/badge/8%20-%20FAQ-FFC107)](#faq) | [![12. Perfil](https://img.shields.io/badge/12%20-%20Perfil-212121)](#perfil-do-github) |


---

<h2 id="tecnologias-utilizadas">2. ⚙ Tecnologias Utilizadas:</h2>

| Camada | Tecnologias | Descrição |
| :----- | :---------- | :-------- |
| **Linguagem** | ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) | Core da automação , login e cadastro |
| **Automação** | ![PyAutoGUI](https://img.shields.io/badge/PyAutoGUI-3776AB?style=flat-square&logo=python&logoColor=white) | Automação de mouse e teclado , cliques e digitação |
| **Dados** | ![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white) | Leitura e manipulação do CSV |


---

<h2 id="como-acessar">3. 🚀 Como Acessar:</h2>

> Este projeto não tem acesso Online. É um bot local que roda na sua máquina , abre o seu Navegador e Cadastra no Sistema.

<div align="left">
  <a href="https://bot-process-automation-python.onrender.com"
    target="_blank" rel="noopener noreferrer" aria-label="Acessar a aplicação do Bot"
  >
    <img src="src/assets/images/botao.webp" height="70" alt="Acessar o Bot">
  </a>
</div>

---

<h2 id="funcionalidades">4. 🧩 Funcionalidades Principais:</h2>

<h3>As principais Funcionalidades desse Projeto:</h3>

| Funcionalidade | Descrição |
| :------------- | :-------- |
| 🌐 **Abrir Navegador** | Abre o Chrome , acessa a tela de login e aguarda o carregamento |
| 🔐 **Login Automático** | Preenche e-mail e senha informados na execução, sem salvar credencial |
| 📄 **Ler CSV** | Lê `produtos.csv` com `Pandas` e exibe a tabela no terminal |
| 📝 **Cadastrar Produtos** | Cadastra cada produto: código , marca , tipo , categoria , preço , custo e observação |
| 🔁 **Loop até o Fim** | Repete o cadastro até o fim da tabela, com scroll entre produtos |
| 📍 **Descobrir Coordenadas** | `get_position.py` mostra `x` e `y` do mouse para ajustar as coordenadas |


---

<h2 id="destaques-tecnicos">5. 💻 Destaques Técnicos:</h2>

<h3> 🛑 FAILSAFE Ligado:</h3>

> O `main.py` usa `pyautogui.FAILSAFE = True` e `pyautogui.PAUSE = 0.5`. Se o bot sair do controle, é só jogar o mouse no canto superior esquerdo da tela que ele para na hora. Sem isso, um bot de clique pode travar a máquina.

<h3> 🔐 Segurança sem Credencial no Código:</h3>

> Nenhuma credencial fica salva no código. O bot pede e-mail e senha na execução via `input()`. Nunca coloque e-mail ou senha direto no código.

<h3> 📍 Coordenadas Separadas em Constantes:</h3>

> As coordenadas ficam em constantes no topo do `main.py`: `COORD_CHROME_TASKBAR`, `COORD_CHROME_WINDOW`, `COORD_CODE_FIELD` e `COORD_LOGIN_FIELD`. Se a tela mudar , ajusta só as constantes — não precisa caçar clique no meio do código. O `get_position.py` descobre os valores novos.

<h3> ⚠ Observação Vazia Não Quebra o Cadastro:</h3>

> O `register_products()` verifica `pd.isna(notes)` antes de escrever a observação. Se `obs` estiver vazia, ele pula o campo e segue o cadastro — sem digitar `nan` no sistema.


---


<h2 id="como-funciona">6. ⚡ Como Funciona por Dentro:</h2>

<h3>Fluxo de uma execução do bot:</h3>

| Passo | O que acontece |
| :----: | :------------- |
| **01** | Usuário executa `python main.py` e informa e-mail e senha via `input()` |
| **02** | `open_browser()` clica no Chrome, abre a tela de login e aguarda 3s |
| **03** | `do_login()` preenche e-mail , senha e entra no sistema |
| **04** | `Pandas` lê `src/data/produtos.csv` com `codigo`, `marca`, `tipo`, `categoria`, `preco_unitario`, `custo` e `obs` |
| **05** | `register_products()` faz loop linha por linha: clica , digita , dá `tab` , confirma com `enter` e faz scroll |

> Sem digitação manual. Sem copiar e colar. Sem cadastro um por um. É CSV + `Pandas` + `PyAutoGUI` + loop.

<h3>Por que <code>PyAutoGUI</code> e não API ❓</h3>

> O `PyAutoGUI` simula o usuário real: clique , digitação e `tab`. Quando o sistema não tem API , é a única forma de automatizar o cadastro sem mudar o sistema.

<h3>Como ajustar as coordenadas:</h3>

```bash
python get_position.py
```

> Mova o mouse até o campo desejado , anote os valores de `x` e `y` e atualize as constantes em `main.py`. As coordenadas do `main.py` foram ajustadas para uma tela específica — se a sua tela for diferente , ajuste antes de rodar.

---

<h2 id="como-contribuir">7. 🤝 Como Contribuir:</h2>

> Deseja melhorar o design ou adicionar um novo recurso ❓. Siga o Fluxo Oficial:

| Fase   | Ação     | Link / Comando |
| :----: | :------- | :------------- |
| **01** | **Fork** | [![Fork](https://img.shields.io/badge/-Fazer%20Fork-blue?style=flat-square&logo=github)](https://github.com/Domisnnet/Bot-Process-Automation-Python/fork) |
| **02** | **Branch** | `git checkout -b feature/novo-campo` |
| **03** | **Commit** | `git commit -m 'feat: add novo campo'` |
| **04** | **Push** | `git push origin feature/novo-campo` |
| **05** | **PR** | [![Abrir PR](https://img.shields.io/badge/-Abrir%20PR-green?style=flat-square&logo=git)](https://github.com/Domisnnet/Bot-Process-Automation-Python/compare) |

<h3>🐛 Encontrou um problema ❓</h3>

> Se algo não estiver funcionando como esperado, não hesite em abrir um Chamado:

[![Issues Abertas](https://img.shields.io/github/issues/Domisnnet/Bot-Process-Automation-Python?style=flat-square&color=red&logo=github)](https://github.com/Domisnnet/Bot-Process-Automation-Python/issues)
[![Report Bug](https://img.shields.io/badge/Reportar-Erro-critical?style=flat-square&logo=github)](https://github.com/Domisnnet/Bot-Process-Automation-Python/issues/new)


---

<h2 id="faq">8. 🧠 Perguntas Frequentes:</h2>

<details>
<summary><strong>O Bot clicou no lugar errado. E agora? ❓</strong></summary>
<p>
  🖱️<strong>Resposta:</strong> As coordenadas em <code>main.py</code> foram ajustadas para uma tela específica. Rode <code>python get_position.py</code> , anote os valores de <code>x</code> e <code>y</code> do campo correto e atualize as constantes em <code>main.py</code>.
</p>
</details>

<details>
<summary><strong>Como paro o Bot no meio da execução? ❓</strong></summary>
<p>
  🛑<strong>Resposta:</strong> Jogue o mouse no canto superior esquerdo da tela. O <code>FAILSAFE = True</code> interrompe o Bot na hora. Também dá para usar <code>Ctrl + C</code> no terminal.
</p>
</details>

<details>
<summary><strong>Onde coloco meu e-mail e senha? ❓</strong></summary>
<p>
  🔑<strong>Resposta:</strong> Em lugar nenhum do código. O Bot pede os dados na execução via <code>input()</code>. Nunca coloque e-mail ou senha direto no código.
</p>
</details>

<details>
<summary><strong>Posso usar este projeto como base? ❓</strong></summary>
<p>
  🤝<strong>Resposta:</strong> Com certeza! O projeto é <code>Open Source</code> sob <code>Licença MIT</code>. Sinta-se livre para clonar , estudar e adaptar. Só não se esqueça de dar os devidos Créditos ao Autor Original do Projeto.
</p>
</details>


---

<h2 id="codigo-fonte">9. 💻 Código Fonte:</h2>

<h3>Conheça a Estrutura e Organização desse Projeto:</h3>

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PyAutoGUI](https://img.shields.io/badge/PyAutoGUI-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
[![Repositório](https://img.shields.io/badge/Reposit%C3%B3rio-Domisnnet%2FBot--Process--Automation--Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://github.com/Domisnnet/Bot-Process-Automation-Python)


---

<h2 id="creditos">10. 📝 Créditos & Reconhecimentos:</h2>

<h3>Créditos aos Envolvidos no Projeto:</h3>

| Atribuição | Responsável / Recurso | Descrição |
| :--------- | :-------------------- | :---------- |
| **Python Dev** | **DomisDev** | Bot principal , login , cadastro e utilitário de coordenadas |
| **Curso** | **Hashtag Treinamentos** | Intensivão de Python , base do estudo de RPA |
| **Automação** | **PyAutoGUI** | Cliques , digitação e controle do mouse e teclado |
| **Dados** | **Pandas** | Leitura e manipulação do CSV |


---

<h2 id="licenca">11. 📄 Licença:</h2>

Este Projeto está Licenciado sob a:  &nbsp;![Licença MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square) &nbsp; e também é: `Open Source.`


---

<h2 id="perfil-do-github">12. 👨💻 Perfil do GitHub:</h2>

<h4>Para conhecer os meus Projetos acesse o <code>Perfil Oficial</code> no <code>GitHub:</code></h4>

<div align="left">
  <a href=
    "https://github.com/Domisnnet" target="_blank" rel="noopener noreferrer" 
    aria-label="Perfil Oficial"
  >
    <img src="src/assets/images/DomisDev.png" width="90" alt="Acessar perfil GitHub">
  </a>
</div>

<div align="center">
  <p>
    <a href="#sobre-o-projeto" aria-label="Voltar ao Início do Projeto">
      <img src=
      "https://img.shields.io/badge/⬆️%20VOLTAR%20AO%20TOPO-26FF00?style=flat&labelColor=111827&color=0A0F1C" alt="Voltar ao Topo" style="height: 30px;"
      />
    </a>
  </p>
</div>
