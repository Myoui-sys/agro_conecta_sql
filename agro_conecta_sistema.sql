
CREATE DATABASE agro_conecta;
USE agro_conecta;

-- Tabela da Prefeitura
CREATE TABLE prefeitura (
    id_prefeitura INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    cnpj CHAR(14) NOT NULL UNIQUE,
    razao_social VARCHAR(150) NOT NULL,
    municipio VARCHAR(150) NOT NULL,
    codigo_ibge CHAR(7) NOT NULL UNIQUE,
    uf CHAR(2) NOT NULL,
    secretaria_responsavel VARCHAR(150) NOT NULL,
    cep CHAR(8) NOT NULL,
    logradouro VARCHAR(150) NOT NULL,
    numero VARCHAR(10),
    complemento VARCHAR(150),
    bairro VARCHAR(100) NOT NULL,
    telefone VARCHAR(20) NOT NULL,
    email_institucional VARCHAR(100) NOT NULL
);

-- Tabela de Agricultores
CREATE TABLE agricultores (
    id_agricultor INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    tipo_cadastro ENUM(
        'individual',
        'associacao',
        'cooperativa'
    ) NOT NULL DEFAULT 'individual',
    nome VARCHAR(150) NOT NULL,
    cpf CHAR(11) NOT NULL UNIQUE,
    caf VARCHAR(30) UNIQUE,
    cnpj CHAR(14) UNIQUE,
    telefone VARCHAR(20),
    email VARCHAR(100),
    municipio VARCHAR(150) NOT NULL,
    uf CHAR(2) NOT NULL,
    cep CHAR(8),
    logradouro VARCHAR(150),
    numero VARCHAR(10),
    complemento VARCHAR(150),
    bairro VARCHAR(100),
    status ENUM(
        'ativo',
        'inativo'
    ) NOT NULL DEFAULT 'ativo'
);

-- Tabela de Produtos
CREATE TABLE produtos (
    id_produto INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    categoria VARCHAR(80) NOT NULL,
    unidade_padrao VARCHAR(20) NOT NULL
);

-- Tabela de Editais
CREATE TABLE editais (
    id_edital INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    id_prefeitura INT NOT NULL,
    titulo VARCHAR(150) NOT NULL,
    descricao TEXT,
    data_abertura DATE NOT NULL,
    data_encerramento DATE NOT NULL,
    status ENUM(
        'aberto',
        'encerrado',
        'cancelado'
    ) NOT NULL DEFAULT 'aberto',
    CHECK (data_encerramento >= data_abertura),
    FOREIGN KEY (id_prefeitura)
        REFERENCES prefeitura(id_prefeitura)
);

-- Tabela Relacional de Agricultor e Produto
CREATE TABLE agricultor_produto (
    id_agricultor INT NOT NULL,
    id_produto INT NOT NULL,
    quantidade DECIMAL(10,2) NOT NULL,
    observacao VARCHAR(255),
    PRIMARY KEY (id_agricultor, id_produto),
    FOREIGN KEY (id_agricultor)
        REFERENCES agricultores(id_agricultor),
    FOREIGN KEY (id_produto)
        REFERENCES produtos(id_produto),
    CHECK (quantidade >= 0)
);

-- Tabela Relacional de Edital e Produto
CREATE TABLE edital_produto (
    id_edital INT NOT NULL,
    id_produto INT NOT NULL,
    quantidade_solicitada DECIMAL(10,2) NOT NULL,
    PRIMARY KEY (id_edital, id_produto),
    FOREIGN KEY (id_edital)
        REFERENCES editais(id_edital),
    FOREIGN KEY (id_produto)
        REFERENCES produtos(id_produto),
    CHECK (quantidade_solicitada > 0)
);
