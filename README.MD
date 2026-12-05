# CANES — Catálogo web

## Sobre o projeto

O CANES é um projeto acadêmico que estou desenvolvendo durante minhas aulas de Python e Django, com o objetivo de colocar em prática os conhecimentos adquiridos em programação e desenvolvimento web.

Durante o desenvolvimento, venho trabalhando com a criação de páginas HTML, configuração de rotas, funções em Python, templates do Django, banco de dados SQLite e organização dos arquivos do projeto.

O sistema apresenta um catálogo de produtos e um painel de pedidos, permitindo consultar informações, acompanhar indicadores e realizar operações de cadastro, edição e exclusão.

O projeto começou utilizando dados fictícios definidos diretamente no Python e evoluiu para a implementação de operações CRUD com armazenamento em banco de dados.

## Funcionalidades

- **Página inicial:** apresentação do projeto CANES.
- **Catálogo de produtos:** exibição de produtos, preços, quantidades em estoque e disponibilidade.
- **Indicadores do catálogo:** quantidade de produtos cadastrados, produtos disponíveis e valor total em estoque.
- **Filtros de produtos:** opções para visualizar todos os produtos, disponíveis e indisponíveis.
- **Cadastro de produtos:** inclusão de novos produtos no banco SQLite.
- **Edição de produtos:** atualização do nome, preço e quantidade em estoque.
- **Exclusão de produtos:** remoção de produtos sem pedidos vinculados.
- **Painel de pedidos:** apresentação de clientes, produtos, quantidades, valores e situações.
- **Indicadores de pedidos:** cálculo do total de pedidos, pendentes, concluídos e valor total.
- **Cadastro de pedidos:** registro de novos pedidos vinculados aos produtos cadastrados.
- **Edição de pedidos:** atualização das informações de pedidos existentes.
- **Exclusão lógica de pedidos:** retirada dos pedidos da listagem, preservando seus registros no banco de dados.
- **Proteção de registros:** impedimento da exclusão de produtos vinculados a pedidos.
- **Saudação personalizada:** exibição de mensagens utilizando o nome informado na URL.
- **Componentes reutilizáveis:** utilização de templates para organizar cabeçalho, rodapé e mensagens informativas.
- **Páginas responsivas:** adaptação dos elementos visuais para diferentes tamanhos de tela.
- **Testes automatizados:** verificação de funcionalidades utilizando o sistema de testes do Django.

## Tecnologias utilizadas

- **Python:** desenvolvimento das funções, condições, repetições, cálculos e regras de negócio.
- **Django:** criação das views, modelos, formulários, rotas e renderização dos templates.
- **SQLite:** armazenamento dos produtos e pedidos cadastrados.
- **HTML5:** estruturação das páginas.
- **CSS3:** estilização e responsividade.
- **JavaScript:** funcionamento dos filtros do catálogo.
- **Git e GitHub:** versionamento e publicação do código.
- **VS Code:** ambiente utilizado para o desenvolvimento.

## Estrutura do projeto

O projeto está organizado em pastas para separar as configurações do Django, as regras de negócio e os arquivos utilizados na interface.

- `config/` — configurações gerais e rotas principais do projeto.
- `core/` — aplicativo responsável pelas páginas e funcionalidades.
- `core/models.py` — definição dos modelos Produto e Pedido.
- `core/forms.py` — formulários utilizados para cadastro e edição.
- `core/views.py` — funções responsáveis pelo processamento das requisições.
- `core/urls.py` — definição das rotas do aplicativo.
- `core/service.py` — funções auxiliares para cálculos dos indicadores.
- `core/tests.py` — testes automatizados do projeto.
- `core/migrations/` — arquivos de migração do banco de dados.
- `core/templates/core/` — templates HTML das páginas.
- `core/templates/core/partials/` — componentes HTML reutilizáveis.
- `core/static/core/css/style.css` — estilos compartilhados.
- `manage.py` — gerenciamento do projeto Django.
- `requirements.txt` — dependências necessárias para executar o projeto.

## Instalação e execução

Para executar o projeto localmente, é necessário ter o Python e o Git instalados.

### Windows — PowerShell

Clone o repositório:

```powershell
git clone https://github.com/Anderssantos/CANES-Catalogo.git
cd CANES-Catalogo
```

Crie o ambiente virtual e instale as dependências:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Prepare o banco de dados e execute o servidor:

```powershell
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py runserver
```

Depois, abra o navegador e acesse:

`http://127.0.0.1:8000/`

## Páginas e rotas do projeto

| Rota | Descrição |
|---|---|
| `/` | Página inicial do CANES |
| `/catalogo/` | Catálogo de produtos |
| `/pedidos/` | Painel de acompanhamento de pedidos |
| `/produtos/novo/` | Cadastro de produtos |
| `/produtos/<id>/editar/` | Edição de produtos |
| `/produtos/<id>/excluir/` | Confirmação de exclusão de produtos |
| `/pedidos/novo/` | Cadastro de pedidos |
| `/pedidos/<id>/editar/` | Edição de pedidos |
| `/pedidos/<id>/excluir/` | Confirmação de exclusão lógica de pedidos |
| `/ola/Anderson/` | Exemplo de saudação personalizada |
| `/sobre/` | Informações sobre o projeto |

Nas rotas de edição e exclusão, `<id>` representa o identificador do registro no banco de dados.

## Banco de dados

O projeto utiliza o SQLite, banco de dados padrão do Django.

Foram criados dois modelos principais:

**Produto**

- Nome
- Preço
- Quantidade em estoque

**Pedido**

- Número do pedido
- Cliente
- Produto relacionado
- Preço unitário
- Quantidade
- Situação
- Data de exclusão lógica

Os pedidos são relacionados aos produtos por meio de uma chave estrangeira (`ForeignKey`).

O sistema utiliza `models.PROTECT` para impedir a exclusão de produtos que possuem pedidos vinculados.

Na exclusão lógica, o pedido deixa de aparecer na listagem, mas permanece armazenado para preservar o histórico.

## Testes automatizados

Implementei testes automatizados utilizando o `TestCase` do Django, para verificar o funcionamento de partes do sistema.

Os testes incluem:

- Cadastro de produtos.
- Cálculo do valor em estoque.
- Acesso à página do catálogo.
- Cadastro de pedidos.
- Exclusão lógica de pedidos.

Para executar os testes:

```powershell
.\.venv\Scripts\python.exe manage.py test core
```

Também é possível verificar as configurações e as migrações do projeto:

```powershell
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe manage.py makemigrations --check --dry-run
```

## Aprendizados durante o desenvolvimento

Durante as aulas e o desenvolvimento do CANES, venho aprendendo a trabalhar com a estrutura de um projeto Django e a integrar o Python com páginas HTML.

Pratiquei a utilização de variáveis, listas, dicionários, estruturas condicionais, laços de repetição e funções para calcular e organizar informações.

Também aprendi a utilizar templates reutilizáveis, evitando repetir códigos em diferentes páginas.

Com a evolução do projeto, passei a trabalhar com modelos Django, formulários, migrações, relacionamentos entre tabelas e operações CRUD.

Outro aprendizado importante foi entender como preservar registros, validar informações e utilizar testes automatizados para verificar o funcionamento das funcionalidades implementadas.

Além disso, continuo utilizando o Git e o GitHub para acompanhar as alterações realizadas e manter o projeto atualizado.

## Observações

Este projeto possui finalidade educacional e continua em desenvolvimento.

O sistema mantém alguns produtos e pedidos fictícios definidos diretamente no código Python, utilizados nas primeiras atividades.

Os novos registros são armazenados no banco SQLite e podem ser cadastrados, editados e excluídos por meio das funcionalidades CRUD.

Os registros fictícios definidos diretamente no código não possuem os mesmos recursos de edição e exclusão dos registros cadastrados no banco.

Novas funcionalidades e melhorias poderão ser incorporadas conforme o avanço das aulas.

## Desenvolvedor

**Anderson Santos**

Estudante de desenvolvimento web, com foco no aprimoramento dos conhecimentos em Python, Django, HTML, CSS e JavaScript.

**GitHub:** https://github.com/Anderssantos
