
CREATE DATABASE IF NOT EXISTS agro_conecta_sistema
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

USE agro_conecta_sistema;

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
    telefone VARCHAR(20),
    email_institucional VARCHAR(100) NOT NULL,
    status ENUM(
        'ativo',
        'inativo'
    ) NOT NULL DEFAULT 'ativo'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;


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
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;


-- Tabela de Produtos

CREATE TABLE produtos (
    id_produto INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    categoria VARCHAR(80) NOT NULL,
    unidade_padrao VARCHAR(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;


-- Tabela de Editais

CREATE TABLE editais (
    id_edital INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    id_prefeitura INT NOT NULL,
    titulo VARCHAR(150) NOT NULL,
    descricao TEXT,
    telefone VARCHAR(20),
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
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;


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
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;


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
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;


-- Tabela de Escolas

CREATE TABLE escolas (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(200) NOT NULL,
    cnpj VARCHAR(18),
    codigo_inep VARCHAR(20),
    tipo_escola VARCHAR(50),
    nivel_ensino VARCHAR(100),
    telefone VARCHAR(20),
    email VARCHAR(150),
    cep VARCHAR(10),
    endereco VARCHAR(200),
    numero VARCHAR(20),
    complemento VARCHAR(100),
    bairro VARCHAR(100),
    cidade VARCHAR(100),
    UF CHAR(2),
    data_cadastro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    data_atualizacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        ON UPDATE CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;


-- Visualizar as tabelas criadas

SHOW TABLES;
