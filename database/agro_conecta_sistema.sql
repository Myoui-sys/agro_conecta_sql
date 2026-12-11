-- =====================================================================
-- Agro Conecta - Script completo do banco (do zero)
--
-- Cria o banco, as tabelas e os dados iniciais, já com:
-- - editais e editais_produto usando a chave id_edital;
-- - editais.exige_caf (1 = o edital exige CAF do agricultor);
-- - preço por kg nos produtos do agricultor e preço máximo nos editais;
-- - agricultor com município da lista (id_prefeitura) OU digitado
--   (colunas municipio e uf), como o João Silva de Limoeiro/PE;
-- - dados de demonstração da compatibilidade.
--
-- ATENÇÃO: a primeira linha APAGA o banco agro_conecta_sistema
-- (se existir) e todos os dados dele.
-- =====================================================================

DROP DATABASE IF EXISTS agro_conecta_sistema;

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
    teto_gastos DECIMAL(12,2),
    status ENUM('ativo', 'inativo') NOT NULL DEFAULT 'ativo',
    CHECK (teto_gastos IS NULL OR teto_gastos >= 0)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;


-- Tabela de Agricultores

CREATE TABLE agricultores (
    id_agricultor INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    id_prefeitura INT NULL,
    municipio VARCHAR(150),
    uf CHAR(2),
    tipo_cadastro ENUM(
        'individual',
        'associacao',
        'cooperativa'
    ) NOT NULL DEFAULT 'individual',
    nome VARCHAR(150) NOT NULL,
    cpf CHAR(11) UNIQUE,
    caf VARCHAR(30) UNIQUE,
    cnpj CHAR(14) UNIQUE,
    telefone VARCHAR(20),
    email VARCHAR(100),
    cep CHAR(8),
    logradouro VARCHAR(150),
    numero VARCHAR(10),
    complemento VARCHAR(150),
    bairro VARCHAR(100),
    status ENUM('ativo', 'inativo') NOT NULL DEFAULT 'ativo',
    data_cadastro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    data_atualizacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        ON UPDATE CURRENT_TIMESTAMP,

    CONSTRAINT fk_agricultores_prefeitura
        FOREIGN KEY (id_prefeitura)
        REFERENCES prefeitura(id_prefeitura)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;


-- Tabela de Produtos

CREATE TABLE produtos (
    id_produto INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    categoria VARCHAR(80) NOT NULL,
    unidade_padrao VARCHAR(20) NOT NULL DEFAULT 'kg',
    status ENUM('ativo', 'inativo') NOT NULL DEFAULT 'ativo',
    CHECK (unidade_padrao = 'kg')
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
    orcamento_total DECIMAL(12,2),
    exige_caf BOOLEAN NOT NULL DEFAULT TRUE,
    status ENUM(
        'aberto',
        'encerrado',
        'cancelado'
    ) NOT NULL DEFAULT 'aberto',
    data_cadastro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    data_atualizacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        ON UPDATE CURRENT_TIMESTAMP,

    CHECK (data_encerramento >= data_abertura),
    CHECK (orcamento_total IS NULL OR orcamento_total >= 0),

    CONSTRAINT fk_editais_prefeitura
        FOREIGN KEY (id_prefeitura)
        REFERENCES prefeitura(id_prefeitura)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;


-- Tabela Relacional de Agricultor e Produto

CREATE TABLE agricultor_produto (
    id_agricultor INT NOT NULL,
    id_produto INT NOT NULL,
    quantidade DECIMAL(10,2) NOT NULL,
    preco_por_kg DECIMAL(10,2),
    observacao VARCHAR(255),
    status ENUM('ativo', 'inativo') NOT NULL DEFAULT 'ativo',
    data_cadastro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    data_atualizacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        ON UPDATE CURRENT_TIMESTAMP,

    PRIMARY KEY (id_agricultor, id_produto),

    CONSTRAINT fk_agricultor_produto_agricultor
        FOREIGN KEY (id_agricultor)
        REFERENCES agricultores(id_agricultor),

    CONSTRAINT fk_agricultor_produto_produto
        FOREIGN KEY (id_produto)
        REFERENCES produtos(id_produto),

    CHECK (quantidade >= 0),
    CHECK (preco_por_kg IS NULL OR preco_por_kg > 0)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;


-- Tabela Relacional de editais e Produto

CREATE TABLE editais_produto (
    id_edital INT NOT NULL,
    id_produto INT NOT NULL,
    quantidade_solicitada DECIMAL(10,2) NOT NULL,
    preco_maximo_kg DECIMAL(10,2),

    PRIMARY KEY (id_edital, id_produto),

    CONSTRAINT fk_editais_produto_edital
        FOREIGN KEY (id_edital)
        REFERENCES editais(id_edital),

    CONSTRAINT fk_editais_produto_produto
        FOREIGN KEY (id_produto)
        REFERENCES produtos(id_produto),

    CHECK (quantidade_solicitada > 0),
    CHECK (preco_maximo_kg IS NULL OR preco_maximo_kg > 0)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;


-- Tabela de Escolas

CREATE TABLE escolas (
    id INT AUTO_INCREMENT PRIMARY KEY,
    id_prefeitura INT NOT NULL,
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
        ON UPDATE CURRENT_TIMESTAMP,

    CONSTRAINT fk_escolas_prefeitura
        FOREIGN KEY (id_prefeitura)
        REFERENCES prefeitura(id_prefeitura)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;


-- Inserção de dados na tabela Prefeitura

INSERT INTO prefeitura (
    cnpj,
    razao_social,
    municipio,
    codigo_ibge,
    uf,
    secretaria_responsavel,
    cep,
    logradouro,
    numero,
    complemento,
    bairro,
    telefone,
    email_institucional
) VALUES
(
    '10114502000105',
    'Prefeitura Municipal de Itacuruba',
    'Itacuruba',
    '2607406',
    'PE',
    'Secretaria de Agricultura, Pecuária e Abastecimento',
    '56430000',
    'Avenida Patriarca Aníbal Alves Cantarelli',
    'S/N',
    NULL,
    'Centro',
    '8738931142',
    'prefeitura@itacuruba.pe.gov.br'
),
(
    '10347888000197',
    'Prefeitura Municipal de Ingazeira',
    'Ingazeira',
    '2607109',
    'PE',
    'Secretaria de Agricultura, Meio Ambiente e Reforma Agrária',
    '56830000',
    'Avenida Albino Feitosa',
    '31',
    NULL,
    'Centro',
    NULL,
    'ouvidoria@ingazeira.pe.gov.br'
),
(
    '10279107000174',
    'Prefeitura Municipal de Calumbi',
    'Calumbi',
    '2603405',
    'PE',
    'Não informado',
    '56930000',
    'Rua Luis de Melo',
    '10',
    NULL,
    'Não informado',
    '87992049048',
    'prefeitura@calumbi.pe.gov.br'
),
(
    '10348050000118',
    'Prefeitura Municipal de Solidão',
    'Solidão',
    '2614402',
    'PE',
    'Não informado',
    '56795000',
    'Rua Luiz Carolino',
    '184',
    NULL,
    'Centro',
    NULL,
    'prefeituradesolidao@hotmail.com'
),
(
    '11097367000191',
    'Prefeitura Municipal de Salgadinho',
    'Salgadinho',
    '2612109',
    'PE',
    'Secretaria de Produção Rural',
    '55675000',
    'Rua Antônio Gomes de Moura',
    'S/N',
    NULL,
    'Centro',
    '8136541109',
    'ouvidoria@salgadinho.pe.gov.br'
);


-- Inserção de dados na tabela Agricultores

-- O município do agricultor vem da tabela Prefeitura (campo id_prefeitura)
-- ou é digitado (campos municipio e uf), quando não está na lista.

INSERT INTO agricultores (
    id_prefeitura,
    tipo_cadastro,
    nome,
    cpf,
    caf,
    cnpj,
    telefone,
    email,
    status
) VALUES
(
    1,
    'individual',
    'João Silva',
    '00000000001',
    'PE012345678901',
    NULL,
    '81990000001',
    NULL,
    'ativo'
),
(
    2,
    'individual',
    'Maria Santos',
    '00000000002',
    'PE012345678902',
    NULL,
    '81987654322',
    NULL,
    'ativo'
),
(
    3,
    'individual',
    'Pedro Oliveira',
    '00000000003',
    NULL,
    NULL,
    '81987654323',
    NULL,
    'ativo'
),
(
    4,
    'individual',
    'Ana Costa',
    '00000000004',
    NULL,
    NULL,
    NULL,
    NULL,
    'ativo'
),
(
    5,
    'individual',
    'Carlos Souza',
    '00000000005',
    NULL,
    NULL,
    '81987654325',
    NULL,
    'ativo'
),
(
    1,
    'individual',
    'Lucia Ferreira',
    '00000000006',
    NULL,
    NULL,
    '81987654326',
    NULL,
    'ativo'
),
(
    2,
    'individual',
    'Marcos Lima',
    '00000000007',
    NULL,
    NULL,
    '81987654327',
    NULL,
    'inativo'
),
(
    3,
    'individual',
    'Fernanda Alves',
    '00000000008',
    NULL,
    NULL,
    '81987654328',
    NULL,
    'ativo'
),
(
    4,
    'individual',
    'Roberto Melo',
    '00000000009',
    NULL,
    NULL,
    '81987654329',
    NULL,
    'ativo'
),
(
    5,
    'individual',
    'Camila Rocha',
    '00000000010',
    NULL,
    NULL,
    '81987654330',
    NULL,
    'ativo'
),
(
    5,
    'cooperativa',
    'Cooperativa Raízes do Agreste',
    '00000000011',
    'PE012345678911',
    NULL,
    '81990000002',
    NULL,
    'ativo'
);


-- João Silva é de Limoeiro/PE, município que não está na lista de prefeituras
-- (fica sem id_prefeitura e com o município digitado)

UPDATE agricultores
SET id_prefeitura = NULL, municipio = 'Limoeiro', uf = 'PE'
WHERE id_agricultor = 1;


-- Inserção de dados na tabela Produtos

INSERT INTO produtos (
    nome,
    categoria,
    unidade_padrao
) VALUES
('Macaxeira', 'Raízes e tubérculos', 'kg'),
('Coentro', 'Hortaliças', 'kg'),
('Banana prata', 'Frutas', 'kg'),
('Alface', 'Hortaliças', 'kg'),
('Batata-doce', 'Raízes e tubérculos', 'kg'),
('Feijão verde', 'Grãos', 'kg');


-- Inserção de dados na tabela Relacional de Agricultor e Produto

INSERT INTO agricultor_produto (
    id_agricultor,
    id_produto,
    quantidade,
    preco_por_kg,
    observacao
) VALUES
-- João Silva: macaxeira, coentro (caro) e banana
(1, 1, 200.00, 3.50, 'Produção de macaxeira'),
(1, 2, 80.00, 8.00, 'Produção de coentro'),
(1, 3, 150.00, 4.20, 'Produção de banana prata'),
-- Maria Santos: macaxeira e coentro
(2, 1, 300.00, 3.80, 'Roça de macaxeira'),
(2, 2, 60.00, 6.50, 'Horta de coentro'),
-- Lucia Ferreira: macaxeira e banana (mas sem CAF)
(6, 1, 200.00, 3.00, 'Macaxeira'),
(6, 3, 200.00, 4.00, 'Banana prata'),
-- Cooperativa Raízes do Agreste: alface, batata-doce e feijão verde
(11, 4, 120.00, 5.00, 'Produção de alface'),
(11, 5, 300.00, NULL, 'Produção de batata-doce'),
(11, 6, 90.00, NULL, 'Produção de feijão verde');


-- Inserção de dados na tabela Editais

INSERT INTO editais (
    id_prefeitura,
    titulo,
    descricao,
    telefone,
    data_abertura,
    data_encerramento,
    status
) VALUES
(
    1,
    '001/2027 - Aquisição de Alimentos da Agricultura Familiar',
    'Aquisição de alimentos provenientes da agricultura familiar.',
    '8738931142',
    '2027-01-05',
    '2027-02-05',
    'aberto'
),
(
    2,
    '002/2027 - Fornecimento de Alimentos para Merenda Escolar',
    'Fornecimento de alimentos para a merenda escolar.',
    NULL,
    '2027-01-10',
    '2027-02-10',
    'aberto'
),
(
    3,
    '005/2027 - Aquisição de Produtos Orgânicos',
    'Aquisição de produtos orgânicos da agricultura familiar.',
    '87992049048',
    '2027-02-01',
    '2027-03-01',
    'aberto'
),
(
    4,
    '006/2027 - Fornecimento de Frutas e Verduras',
    'Fornecimento de frutas e verduras para instituições públicas.',
    NULL,
    '2027-02-05',
    '2027-03-05',
    'aberto'
);


-- Inserção de dados na tabela Relacional de Editais e Produto
-- (produtos que cada edital pede; usados pelo motor de compatibilidade)

INSERT INTO editais_produto (
    id_edital,
    id_produto,
    quantidade_solicitada,
    preco_maximo_kg
) VALUES
-- Edital 1 (Itacuruba): macaxeira e banana
(1, 1, 150.00, 4.00),
(1, 3, 100.00, 5.00),
-- Edital 2 (Ingazeira): macaxeira e coentro
(2, 1, 250.00, 4.00),
(2, 2, 50.00, 7.00),
-- Edital 3 (Calumbi): alface, batata-doce e feijão verde
(3, 4, 100.00, NULL),
(3, 5, 200.00, NULL),
(3, 6, 80.00, NULL),
-- Edital 4 (Solidão): banana, alface e coentro
(4, 3, 80.00, 5.00),
(4, 4, 50.00, 6.00),
(4, 2, 30.00, 9.00);


-- CADASTRO DAS ESCOLAS

INSERT INTO escolas (
    id_prefeitura,
    nome,
    cnpj,
    codigo_inep,
    tipo_escola,
    nivel_ensino,
    telefone,
    email,
    cep,
    endereco,
    numero,
    complemento,
    bairro,
    cidade,
    UF
) VALUES
(
    1,
    'Escola Municipal Cicero Freire da Silva',
    NULL,
    '26041901',
    'Pública Municipal',
    'Ensino Fundamental e EJA',
    '(87) 98848-5158',
    NULL,
    '56430-000',
    'Rua Antonio Cabral Campos',
    '300',
    NULL,
    'Centro',
    'Itacuruba',
    'PE'
),
(
    2,
    'Escola Municipal Argemiro Ferreira Veras',
    NULL,
    '26018039',
    'Pública Municipal',
    'Ensino Fundamental e EJA',
    '(87) 3829-1274',
    'emilioprofoto@hotmail.com',
    '56830-000',
    'Avenida 20 de Dezembro',
    '105',
    NULL,
    'Centro',
    'Ingazeira',
    'PE'
),
(
    3,
    'Colegio Municipal Lourival Antonio Simoes',
    NULL,
    '26015617',
    'Pública Municipal',
    'Ensino Fundamental e EJA',
    '(87) 98849-0658',
    NULL,
    '56930-000',
    'Rua Lourival Antonio Simoes',
    'S/N',
    NULL,
    'Centro',
    'Calumbi',
    'PE'
),
(
    4,
    'Escola Municipal Jose Goncalves do Nascimento',
    NULL,
    '26022826',
    'Pública Municipal',
    'Ensino Fundamental',
    '(87) 3830-1140',
    'escolamjgn@hotmail.com',
    '56795-000',
    'Rua Elizeu Luiz de Lima',
    'S/N',
    NULL,
    'Riacho Verde',
    'Solidao',
    'PE'
),
(
    5,
    'Escola Municipal Presidente Medici',
    NULL,
    '26071533',
    'Pública Municipal',
    'Ensino Fundamental',
    '(81) 3654-1195',
    'escolampm1@hotmail.com',
    '55675-000',
    'Praca Gilberto Gouveia',
    '17',
    NULL,
    'Centro',
    'Salgadinho',
    'PE'
);


-- Visualização dos dados cadastrados

SHOW TABLES;

SELECT * FROM prefeitura;
SELECT * FROM agricultores;
SELECT * FROM produtos;
SELECT * FROM agricultor_produto;
SELECT * FROM editais;
SELECT * FROM editais_produto;
SELECT * FROM escolas;


-- Visualização de agricultores e seus respectivos municípios

SELECT
    a.id_agricultor,
    a.nome AS agricultor,
    a.tipo_cadastro,
    COALESCE(p.municipio, a.municipio) AS municipio,
    COALESCE(p.uf, a.uf) AS uf,
    a.status
FROM agricultores a
LEFT JOIN prefeitura p
    ON a.id_prefeitura = p.id_prefeitura;


-- Visualização de prefeitura ativas

SELECT *
FROM prefeitura
WHERE status = 'ativo';


-- Visualização de editais abertos

SELECT *
FROM editais
WHERE status = 'aberto';


-- Visualização de agricultores ativos

SELECT *
FROM agricultores
WHERE status = 'ativo';


-- Visualização dos produtos disponíveis por agricultor

SELECT
    a.nome AS agricultor,
    COALESCE(pr.municipio, a.municipio) AS municipio,
    p.nome AS produto,
    ap.quantidade,
    p.unidade_padrao,
    ap.preco_por_kg,
    ap.status
FROM agricultor_produto ap
INNER JOIN agricultores a
    ON ap.id_agricultor = a.id_agricultor
LEFT JOIN prefeitura pr
    ON a.id_prefeitura = pr.id_prefeitura
INNER JOIN produtos p
    ON ap.id_produto = p.id_produto;


-- Visualização dos produtos solicitados em cada edital

SELECT
    e.titulo AS edital,
    pr.municipio,
    p.nome AS produto,
    ep.quantidade_solicitada,
    p.unidade_padrao,
    ep.preco_maximo_kg
FROM editais_produto ep
INNER JOIN editais e
    ON ep.id_edital = e.id_edital
INNER JOIN prefeitura pr
    ON e.id_prefeitura = pr.id_prefeitura
INNER JOIN produtos p
    ON ep.id_produto = p.id_produto;


-- Visualização de editais e suas respectivas prefeituras

SELECT
    e.titulo AS edital,
    pr.razao_social AS prefeitura,
    pr.municipio,
    e.data_abertura,
    e.data_encerramento,
    e.orcamento_total,
    e.status
FROM editais e
INNER JOIN prefeitura pr
    ON e.id_prefeitura = pr.id_prefeitura;