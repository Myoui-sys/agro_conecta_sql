
# Agro Conecta

## 1. Sobre o projeto

O **Agro Conecta** é um sistema voltado à conexão entre agricultores familiares e prefeituras, permitindo o gerenciamento de informações sobre agricultores individuais, associações, cooperativas, produtos agrícolas, escolas e editais públicos de aquisição de alimentos.

O projeto tem como objetivo organizar e centralizar essas informações, facilitando a divulgação de oportunidades de fornecimento para a merenda escolar e contribuindo para o fortalecimento da agricultura familiar.

## 2. Tecnologias utilizadas

- **Python:** linguagem utilizada no desenvolvimento da aplicação.
- **Flask:** framework utilizado na estruturação da aplicação web.
- **MySQL:** sistema gerenciador de banco de dados relacional.
- **SQL:** linguagem utilizada na criação e manipulação dos dados.
- **MySQL Connector:** biblioteca de conexão entre Python e MySQL.
- **HTML:** estruturação das páginas da aplicação.
- **CSS:** estilização e apresentação das interfaces.
- **Jinja2:** mecanismo de templates utilizado na apresentação de informações dinâmicas.

## 3. Estrutura do projeto

O projeto está organizado em diretórios que separam os arquivos da aplicação, os módulos, as interfaces e o banco de dados.

```text
agro_conecta_sql/
│
├── app.py
├── config.py
├── db.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
│
├── database/
│   └── agro_conecta_sistema.sql
│
├── modulos/
│   ├── __init__.py
│   ├── agricultores.py
│   ├── prefeitura.py
│   ├── editais.py
│   └── produtos.py
│
├── templates/
│   ├── base.html
│   ├── inicio.html
│   │
│   ├── agricultores/
│   │   ├── lista.html
│   │   └── form.html
│   │
│   ├── prefeitura/
│   │   ├── lista.html
│   │   └── form.html
│   │
│   ├── editais/
│   │   ├── lista.html
│   │   └── form.html
│   │
│   └── produtos/
│       ├── lista.html
│       └── form.html
│
└── static/
    └── estilo.css
```

## 4. Estrutura do banco de dados

O banco de dados, denominado `agro_conecta_sistema`, é composto por sete tabelas:

| Tabela | Finalidade |
|---|---|
| `prefeitura` | Armazena os dados das prefeituras cadastradas. |
| `agricultores` | Armazena os dados de agricultores individuais, associações e cooperativas. |
| `produtos` | Mantém o catálogo de produtos agrícolas. |
| `editais` | Armazena os editais publicados pelas prefeituras. |
| `agricultor_produto` | Relaciona os agricultores aos produtos disponíveis e suas quantidades. |
| `edital_produto` | Relaciona os editais aos produtos solicitados e suas quantidades. |
| `escolas` | Armazena os dados das escolas vinculadas às prefeituras. |

## 5. Relacionamentos

O banco utiliza chaves primárias e estrangeiras para estabelecer os relacionamentos e manter a integridade dos dados.

| Relacionamento | Cardinalidade |
|---|---|
| Prefeitura → Editais | 1:N |
| Prefeitura → Escolas | 1:N |
| Agricultores → Agricultor_Produto | 1:N |
| Produtos → Agricultor_Produto | 1:N |
| Editais → Edital_Produto | 1:N |
| Produtos → Edital_Produto | 1:N |

As tabelas `agricultor_produto` e `edital_produto` implementam os relacionamentos muitos para muitos entre agricultores e produtos, e entre editais e produtos.

## 6. Tipos de dados e restrições

Foram utilizados tipos de dados adequados às informações armazenadas, incluindo:

- **INT:** identificadores e relacionamentos.
- **DECIMAL:** quantidades de produtos.
- **CHAR e VARCHAR:** documentos, nomes, endereços e demais informações textuais.
- **TEXT:** descrições dos editais.
- **DATE:** datas de abertura e encerramento.
- **ENUM:** campos com opções predefinidas, como tipos de cadastro e status.

Também foram utilizadas restrições como `PRIMARY KEY`, `FOREIGN KEY`, `NOT NULL`, `UNIQUE`, `AUTO_INCREMENT`, `DEFAULT` e `CHECK`, contribuindo para a integridade e a consistência dos registros.

## 7. Regras de negócio

A estrutura do banco considera as seguintes regras:

- As prefeituras podem publicar vários editais.
- As escolas são vinculadas às respectivas prefeituras.
- Os agricultores podem ser cadastrados individualmente ou como associações e cooperativas.
- O CPF é obrigatório conforme a regra de cadastro definida para o projeto.
- O CAF e o CNPJ são opcionais no cadastro de agricultores.
- Os agricultores podem disponibilizar diferentes produtos.
- As quantidades disponíveis podem ser atualizadas.
- Os editais possuem datas de abertura e encerramento.
- Cada edital pertence a uma prefeitura.
- Os editais podem solicitar diferentes produtos e quantidades.
- O sistema organiza os cadastros e as informações dos editais, sem controlar o processo de inscrição dos agricultores.

## 8. Scripts SQL

O projeto utiliza scripts SQL para criação, estruturação e alimentação do banco de dados.

| Arquivo | Descrição |
|---|---|
| `agro_conecta_sistema.sql` | Script principal com a criação do banco, das tabelas, dos relacionamentos e os dados iniciais. |

**Observação:** o script principal deve ser executado em um banco novo. Evite executar novamente comandos de criação sobre tabelas que já possuem dados.

## 9. Consultas SQL

O projeto utiliza consultas para visualizar e relacionar os dados cadastrados, incluindo:

- Consulta de prefeituras e seus editais.
- Listagem de agricultores e seus produtos disponíveis.
- Consulta dos produtos solicitados nos editais.
- Listagem de escolas vinculadas às prefeituras.
- Consulta de agricultores, prefeituras e editais por status.

## 10. Considerações finais

O Agro Conecta foi desenvolvido para organizar as informações necessárias à conexão entre agricultores familiares e prefeituras.

Sua estrutura relacional permite gerenciar cadastros, produtos agrícolas, disponibilidade de produção, escolas e editais públicos, servindo como base para o desenvolvimento da aplicação web.

## Repositório

GitHub: https://github.com/Myoui-sys/agro_conecta_sql

---

**Projeto Integrador — Curso de Programador de Sistemas**

**Senac Pernambuco**

**Agro Conecta — Conectando a agricultura familiar às oportunidades da alimentação escolar.**
