
USE agro_conecta_sistema;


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

INSERT INTO agricultores (
    tipo_cadastro,
    nome,
    cpf,
    caf,
    cnpj,
    telefone,
    email,
    municipio,
    uf,
    status
) VALUES
(
    'individual',
    'João Silva',
    '00000000001',
    NULL,
    NULL,
    '81990000001',
    NULL,
    'Vitória de Santo Antão',
    'PE',
    'ativo'
),
(
    'individual',
    'Maria Santos',
    '00000000002',
    NULL,
    NULL,
    '81987654322',
    NULL,
    'Caruaru',
    'PE',
    'ativo'
),
(
    'individual',
    'Pedro Oliveira',
    '00000000003',
    NULL,
    NULL,
    '81987654323',
    NULL,
    'Garanhuns',
    'PE',
    'ativo'
),
(
    'individual',
    'Ana Costa',
    '00000000004',
    NULL,
    NULL,
    NULL,
    NULL,
    'Petrolina',
    'PE',
    'ativo'
),
(
    'individual',
    'Carlos Souza',
    '00000000005',
    NULL,
    NULL,
    '81987654325',
    NULL,
    'Gravatá',
    'PE',
    'ativo'
),
(
    'individual',
    'Lucia Ferreira',
    '00000000006',
    NULL,
    NULL,
    '81987654326',
    NULL,
    'Olinda',
    'PE',
    'ativo'
),
(
    'individual',
    'Marcos Lima',
    '00000000007',
    NULL,
    NULL,
    '81987654327',
    NULL,
    'Bezerros',
    'PE',
    'inativo'
),
(
    'individual',
    'Fernanda Alves',
    '00000000008',
    NULL,
    NULL,
    '81987654328',
    NULL,
    'Igarassu',
    'PE',
    'ativo'
),
(
    'individual',
    'Roberto Melo',
    '00000000009',
    NULL,
    NULL,
    '81987654329',
    NULL,
    'Arcoverde',
    'PE',
    'ativo'
),
(
    'individual',
    'Camila Rocha',
    '00000000010',
    NULL,
    NULL,
    '81987654330',
    NULL,
    'Vitória de Santo Antão',
    'PE',
    'ativo'
),
(
    'cooperativa',
    'Cooperativa Raízes do Agreste',
    '00000000011',
    NULL,
    NULL,
    '81990000002',
    NULL,
    'Gravatá',
    'PE',
    'ativo'
);


-- Inserção de dados na tabela Produtos

INSERT INTO produtos (
    nome,
    categoria,
    unidade_padrao
) VALUES
('Macaxeira', 'Raízes e tubérculos', 'kg'),
('Coentro', 'Hortaliças', 'maço'),
('Banana prata', 'Frutas', 'kg'),
('Alface', 'Hortaliças', 'unidade'),
('Batata-doce', 'Raízes e tubérculos', 'kg'),
('Feijão verde', 'Grãos', 'kg');


-- Inserção de dados na tabela Relacional de Agricultor e Produto

INSERT INTO agricultor_produto (
    id_agricultor,
    id_produto,
    quantidade,
    observacao
) VALUES
(1, 1, 200.00, 'Produção de macaxeira'),
(1, 2, 80.00, 'Produção de coentro'),
(1, 3, 150.00, 'Produção de banana prata'),
(11, 4, 120.00, 'Produção de alface'),
(11, 5, 300.00, 'Produção de batata-doce'),
(11, 6, 90.00, 'Produção de feijão verde');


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


-- CADASTRO DAS ESCOLAS

INSERT INTO escolas (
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
SELECT * FROM edital_produto;
SELECT * FROM escolas;


-- Visualização de prefeituras ativas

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