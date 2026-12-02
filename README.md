
# Agro Conecta — Banco de Dados

## 1. Sobre o projeto

O **Agro Conecta** é um sistema voltado à conexão entre agricultores familiares e prefeituras, permitindo o gerenciamento de informações sobre agricultores, associações, cooperativas, produtos agrícolas e editais públicos de aquisição de alimentos.

O banco de dados foi desenvolvido utilizando MySQL e tem como objetivo organizar e armazenar as informações necessárias para o funcionamento da plataforma, facilitando o gerenciamento dos cadastros e a consulta dos dados.

## 2. Tecnologias utilizadas

- **MySQL:** Sistema de gerenciamento de banco de dados relacional.
- **SQL:** Linguagem utilizada para criação, consulta e manipulação dos dados.

## 3. Estrutura do banco de dados

O banco de dados é composto por seis tabelas principais:

| Tabela | Finalidade |
|---|---|
| `prefeitura` | Armazena os dados das prefeituras cadastradas. |
| `agricultores` | Armazena os dados dos agricultores individuais, associações e cooperativas. |
| `produtos` | Armazena o catálogo de produtos agrícolas. |
| `editais` | Armazena os editais publicados pelas prefeituras. |
| `agricultor_produto` | Relaciona os agricultores aos produtos disponíveis. |
| `edital_produto` | Relaciona os editais aos produtos solicitados e suas respectivas quantidades. |

## 4. Explicação das tabelas

### 4.1. Prefeitura

Armazena as informações das prefeituras responsáveis pela publicação dos editais.

**Campos:**

| Campo | Tipo de dado | Descrição |
|---|---|---|
| `id_prefeitura` | INT | Identificador único da prefeitura. |
| `cnpj` | CHAR(14) | CNPJ da prefeitura. |
| `razao_social` | VARCHAR(150) | Nome oficial da prefeitura. |
| `municipio` | VARCHAR(150) | Município onde está localizada. |
| `codigo_ibge` | CHAR(7) | Código oficial do município. |
| `uf` | CHAR(2) | Unidade federativa. |
| `secretaria_responsavel` | VARCHAR(150) | Secretaria responsável. |
| `cep` | CHAR(8) | CEP do endereço. |
| `logradouro` | VARCHAR(150) | Nome da rua ou avenida. |
| `numero` | VARCHAR(10) | Número do endereço. |
| `complemento` | VARCHAR(150) | Complemento do endereço. |
| `bairro` | VARCHAR(100) | Bairro da prefeitura. |
| `telefone` | VARCHAR(20) | Telefone para contato. |
| `email_institucional` | VARCHAR(100) | E-mail institucional. |

O campo `id_prefeitura` é utilizado como chave estrangeira na tabela `editais`.

### 4.2. Agricultores

Armazena os dados dos participantes cadastrados na plataforma.

A tabela permite três tipos de cadastro:

- `individual`: Agricultor familiar cadastrado individualmente.
- `associacao`: Associação de agricultores.
- `cooperativa`: Cooperativa de agricultores.

**Campos:**

| Campo | Tipo de dado | Descrição |
|---|---|---|
| `id_agricultor` | INT | Identificador único do cadastro. |
| `tipo_cadastro` | ENUM | Identifica o tipo de cadastro. |
| `nome` | VARCHAR(150) | Nome do agricultor ou organização. |
| `cpf` | CHAR(11) | CPF obrigatório e único. |
| `caf` | VARCHAR(30) | Cadastro da Agricultura Familiar, opcional. |
| `cnpj` | CHAR(14) | CNPJ opcional. |
| `telefone` | VARCHAR(20) | Telefone para contato. |
| `email` | VARCHAR(100) | Endereço de e-mail. |
| `municipio` | VARCHAR(150) | Município do cadastro. |
| `uf` | CHAR(2) | Unidade federativa. |
| `cep` | CHAR(8) | CEP do endereço. |
| `logradouro` | VARCHAR(150) | Rua ou avenida. |
| `numero` | VARCHAR(10) | Número do endereço. |
| `complemento` | VARCHAR(150) | Complemento do endereço. |
| `bairro` | VARCHAR(100) | Bairro do cadastro. |
| `status` | ENUM | Situação do cadastro: ativo ou inativo. |

O campo `tipo_cadastro` permite diferenciar agricultores individuais de associações e cooperativas, sem a necessidade de criar tabelas separadas para cada tipo.

O CPF é obrigatório conforme a regra de negócio definida para o projeto. O CAF e o CNPJ são opcionais.

### 4.3. Produtos

Armazena o catálogo de produtos agrícolas que poderão ser associados aos agricultores e aos editais.

**Campos:**

| Campo | Tipo de dado | Descrição |
|---|---|---|
| `id_produto` | INT | Identificador único do produto. |
| `nome` | VARCHAR(100) | Nome do produto agrícola. |
| `categoria` | VARCHAR(80) | Categoria do produto. |
| `unidade_padrao` | VARCHAR(20) | Unidade de medida padrão. |

Exemplos de categorias:

- Hortaliças;
- Frutas;
- Raízes e tubérculos;
- Grãos;
- Laticínios.

A tabela centraliza os produtos, evitando cadastros duplicados para diferentes agricultores.

### 4.4. Editais

Armazena os editais publicados pelas prefeituras.

**Campos:**

| Campo | Tipo de dado | Descrição |
|---|---|---|
| `id_edital` | INT | Identificador único do edital. |
| `id_prefeitura` | INT | Identifica a prefeitura responsável. |
| `titulo` | VARCHAR(150) | Título do edital. |
| `descricao` | TEXT | Informações complementares. |
| `data_abertura` | DATE | Data de abertura do edital. |
| `data_encerramento` | DATE | Data de encerramento. |
| `status` | ENUM | Situação atual do edital. |

Os status disponíveis são:

- `aberto`;
- `encerrado`;
- `cancelado`.

A tabela possui uma restrição CHECK que impede o cadastro de um edital cuja data de encerramento seja anterior à data de abertura.

Cada edital pertence a uma prefeitura, enquanto uma prefeitura pode publicar vários editais.

### 4.5. Agricultor_Produto

É uma tabela de relacionamento responsável por associar os agricultores aos produtos que possuem disponíveis.

**Campos:**

| Campo | Tipo de dado | Descrição |
|---|---|---|
| `id_agricultor` | INT | Identifica o agricultor. |
| `id_produto` | INT | Identifica o produto. |
| `quantidade` | DECIMAL(10,2) | Quantidade disponível. |
| `observacao` | VARCHAR(255) | Informações adicionais. |

A chave primária é composta por `id_agricultor` e `id_produto`.

Isso permite que um agricultor tenha vários produtos cadastrados e que um mesmo produto esteja disponível para diferentes agricultores.

A quantidade pode ser atualizada sempre que necessário, acompanhando a disponibilidade da produção.

### 4.6. Edital_Produto

É uma tabela de relacionamento responsável por associar os produtos solicitados aos editais.

**Campos:**

| Campo | Tipo de dado | Descrição |
|---|---|---|
| `id_edital` | INT | Identifica o edital. |
| `id_produto` | INT | Identifica o produto solicitado. |
| `quantidade_solicitada` | DECIMAL(10,2) | Quantidade exigida pelo edital. |

A chave primária é composta por `id_edital` e `id_produto`.

Essa estrutura permite que um edital solicite diversos produtos, cada um com uma quantidade específica.

## 5. Relacionamentos entre as tabelas

O banco utiliza chaves primárias (PRIMARY KEY) e chaves estrangeiras (FOREIGN KEY) para estabelecer os relacionamentos entre as tabelas.

| Relacionamento | Cardinalidade | Descrição |
|---|---|---|
| Prefeitura → Editais | 1:N | Uma prefeitura pode publicar vários editais. |
| Agricultores → Agricultor_Produto | 1:N | Um agricultor pode disponibilizar vários produtos. |
| Produtos → Agricultor_Produto | 1:N | Um produto pode estar associado a vários agricultores. |
| Editais → Edital_Produto | 1:N | Um edital pode solicitar vários produtos. |
| Produtos → Edital_Produto | 1:N | Um produto pode ser solicitado em vários editais. |

Os relacionamentos N:N entre agricultores e produtos, e entre editais e produtos, são implementados por meio das tabelas intermediárias.

## 6. Tipos de dados utilizados

Os tipos de dados definem quais informações podem ser armazenadas em cada coluna do banco de dados.

No Agro Conecta, foram utilizados tipos de dados do MySQL de acordo com as características e finalidades das informações.

### 6.1. Tipos numéricos

**INT**

Utilizado para armazenar números inteiros, principalmente identificadores e relacionamentos entre tabelas.

Exemplos:
- `id_prefeitura`;
- `id_agricultor`;
- `id_produto`;
- `id_edital`.

Também é utilizado nas chaves estrangeiras para relacionar os registros entre as tabelas.

**DECIMAL(10,2)**

Utilizado para armazenar números decimais com precisão, permitindo representar valores inteiros e fracionados.

No projeto, é utilizado para representar as quantidades de produtos agrícolas.

Exemplos:
- `quantidade`: 200.00 kg;
- `quantidade_solicitada`: 150.50 kg.

### 6.2. Tipos de texto

**CHAR(n)**

Utilizado para armazenar textos com tamanho fixo, sendo adequado para informações que possuem uma quantidade padronizada de caracteres.

No projeto, é utilizado para:

- `cpf`: CHAR(11), armazenando os 11 dígitos do CPF.
- `cnpj`: CHAR(14), armazenando os 14 dígitos do CNPJ.
- `cep`: CHAR(8), armazenando os 8 dígitos do CEP.
- `uf`: CHAR(2), armazenando a sigla do estado.
- `codigo_ibge`: CHAR(7), armazenando o código do município.

Esses campos utilizam CHAR porque possuem quantidade fixa de caracteres e não são utilizados para operações matemáticas.

**VARCHAR(n)**

Utilizado para armazenar textos com tamanho variável, permitindo que cada registro tenha uma quantidade diferente de caracteres.

No projeto, é utilizado para:

- Nomes de agricultores e prefeituras;
- Razão social;
- Endereços;
- Telefones;
- E-mails;
- Categorias de produtos;
- Unidades de medida;
- CAF e outras informações textuais.

Exemplos:
- `nome`: VARCHAR(150);
- `telefone`: VARCHAR(20);
- `email`: VARCHAR(100).

**TEXT**

Utilizado para armazenar textos maiores, quando a quantidade de caracteres pode ultrapassar o limite normalmente utilizado nos campos VARCHAR.

No projeto, é utilizado no campo `descricao`, responsável por armazenar informações complementares sobre os editais.

### 6.3. Tipo de data

**DATE**

Utilizado para armazenar datas no formato `YYYY-MM-DD` (ano-mês-dia).

No projeto, é utilizado para:

- `data_abertura`: data de início do edital;
- `data_encerramento`: data final do edital.

Exemplo: `2027-01-05`.

### 6.4. Tipo ENUM

**ENUM**

Utilizado quando um campo precisa aceitar apenas valores previamente definidos.

No projeto, é utilizado para controlar informações que possuem opções limitadas.

**Tipo de cadastro dos agricultores:**

```sql
ENUM(
    'individual',
    'associacao',
    'cooperativa'
)
```

**Status dos agricultores:**

```sql
ENUM(
    'ativo',
    'inativo'
)
```

**Status dos editais:**

```sql
ENUM(
    'aberto',
    'encerrado',
    'cancelado'
)
```

A utilização do ENUM ajuda a padronizar os valores cadastrados e evita variações desnecessárias nas informações.

### 6.5. Resumo dos tipos de dados

| Tipo de dado | Finalidade | Exemplos no projeto |
|---|---|---|
| INT | Números inteiros | Identificadores e chaves estrangeiras |
| DECIMAL(10,2) | Números decimais precisos | Quantidades de produtos |
| CHAR(n) | Textos de tamanho fixo | CPF, CNPJ, CEP, UF e código IBGE |
| VARCHAR(n) | Textos de tamanho variável | Nomes, telefones, e-mails e endereços |
| TEXT | Textos maiores | Descrição dos editais |
| DATE | Armazenamento de datas | Abertura e encerramento dos editais |
| ENUM | Valores predefinidos | Tipos de cadastro e status |

### 6.6. Por que esses tipos foram escolhidos?

A escolha dos tipos de dados considera a natureza das informações armazenadas no Agro Conecta.

- Identificadores utilizam INT para facilitar a criação de chaves primárias e estrangeiras.
- CPF, CNPJ, CEP e códigos utilizam CHAR porque são identificadores, não valores para cálculos matemáticos.
- Informações como nomes, endereços e e-mails utilizam VARCHAR por apresentarem tamanhos variáveis.
- Quantidades agrícolas utilizam DECIMAL(10,2) para permitir valores inteiros e fracionados com precisão.
- Datas utilizam DATE para facilitar a organização e comparação dos períodos dos editais.
- ENUM é utilizado para padronizar campos com opções previamente estabelecidas.

Dessa forma, os tipos de dados escolhidos contribuem para a organização, consistência e integridade das informações armazenadas no banco.

## 7. Restrições e propriedades utilizadas

Além dos tipos de dados, foram utilizadas restrições para garantir a integridade das informações.

| Restrição | Finalidade |
|---|---|
| PRIMARY KEY | Identifica exclusivamente cada registro. |
| FOREIGN KEY | Estabelece relacionamentos entre tabelas. |
| NOT NULL | Impede que um campo obrigatório fique vazio. |
| UNIQUE | Impede valores duplicados em determinados campos. |
| AUTO_INCREMENT | Gera identificadores automaticamente. |
| DEFAULT | Define um valor padrão para determinado campo. |
| CHECK | Estabelece condições que os dados precisam respeitar. |

### Exemplos no projeto

**PRIMARY KEY**

Cada tabela possui uma chave primária para identificar seus registros.

**FOREIGN KEY**

A tabela `editais` utiliza `id_prefeitura` para identificar a prefeitura responsável pelo edital.

**NOT NULL**

O nome dos agricultores e o CPF são campos obrigatórios.

**UNIQUE**

O CPF, CNPJ e outros identificadores únicos possuem restrição para evitar duplicidade.

**AUTO_INCREMENT**

Os identificadores são gerados automaticamente pelo MySQL, evitando a necessidade de informar manualmente os IDs durante os INSERTs.

**DEFAULT**

O campo `status` dos agricultores possui valor padrão `ativo`.

**CHECK**

A quantidade disponível dos produtos não pode ser negativa, e a quantidade solicitada nos editais deve ser maior que zero.

## 8. Inserção de dados (INSERT)

Os comandos `INSERT INTO` são utilizados para adicionar registros às tabelas do banco de dados.

Os dados de exemplo foram organizados na seguinte sequência:

1. **Prefeitura:** cadastro das prefeituras participantes.
2. **Agricultores:** cadastro de agricultores individuais, associações e cooperativas.
3. **Produtos:** cadastro dos produtos agrícolas.
4. **Agricultor_Produto:** associação dos produtos aos agricultores e definição das quantidades disponíveis.
5. **Editais:** cadastro dos editais vinculados às prefeituras.
6. **Edital_Produto:** associação dos produtos aos editais e definição das quantidades solicitadas.

A ordem é importante porque algumas tabelas dependem de registros previamente cadastrados em outras.

**Observação:** os dados fictícios utilizados nos testes servem para demonstrar o funcionamento do banco e devem ser substituídos por informações válidas em um ambiente de produção.

## 9. Consultas SQL

Para visualizar os registros cadastrados, podem ser utilizadas consultas como:

```sql
SELECT * FROM prefeitura;

SELECT * FROM agricultores;

SELECT * FROM produtos;

SELECT * FROM agricultor_produto;

SELECT * FROM editais;

SELECT * FROM edital_produto;
```

Para visualizar as tabelas existentes no banco:

```sql
SHOW TABLES;
```

Para consultar os produtos disponíveis por agricultor:

```sql
SELECT
    a.nome AS agricultor,
    p.nome AS produto,
    ap.quantidade,
    p.unidade_padrao
FROM agricultor_produto ap
INNER JOIN agricultores a
    ON ap.id_agricultor = a.id_agricultor
INNER JOIN produtos p
    ON ap.id_produto = p.id_produto;
```

Para consultar os produtos solicitados em cada edital:

```sql
SELECT
    e.titulo AS edital,
    p.nome AS produto,
    ep.quantidade_solicitada,
    p.unidade_padrao
FROM edital_produto ep
INNER JOIN editais e
    ON ep.id_edital = e.id_edital
INNER JOIN produtos p
    ON ep.id_produto = p.id_produto;
```

Para consultar os editais e suas respectivas prefeituras:

```sql
SELECT
    e.titulo AS edital,
    pr.razao_social AS prefeitura,
    pr.municipio,
    e.data_abertura,
    e.data_encerramento,
    e.status
FROM editais e
INNER JOIN prefeitura pr
    ON e.id_prefeitura = pr.id_prefeitura;
```

## 10. Regras de negócio contempladas

A estrutura do banco foi desenvolvida considerando as seguintes regras:

- As prefeituras possuem cadastro próprio e podem publicar vários editais.
- Os agricultores podem ser cadastrados individualmente ou como associações e cooperativas.
- O CPF é obrigatório no cadastro de agricultores e organizações, conforme a regra definida para o projeto.
- O CAF e o CNPJ são campos opcionais.
- Os agricultores podem cadastrar diferentes produtos agrícolas.
- A quantidade disponível de cada produto pode ser atualizada sempre que necessário.
- Os editais possuem datas de abertura e encerramento.
- Cada edital pertence a uma prefeitura.
- Os editais podem solicitar vários produtos, com quantidades específicas.
- Os produtos são centralizados em um catálogo compartilhado.
- O sistema realiza o cadastro e a organização das informações, sem controlar o processo de inscrição dos agricultores nos editais.

## 11. Considerações finais

O banco de dados do Agro Conecta foi estruturado para organizar as informações de prefeituras, agricultores, produtos agrícolas e editais públicos.

A utilização de tabelas relacionais, chaves primárias, chaves estrangeiras, tipos de dados adequados e restrições permite manter a integridade dos registros e facilita a realização de consultas e futuras expansões do sistema.

A estrutura poderá receber novas funcionalidades conforme a evolução do projeto e as necessidades identificadas durante o desenvolvimento.
