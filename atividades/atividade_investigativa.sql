CREATE DATABASE byteguara;
USE byteguara;

CREATE TABLE clientes ( 
	id_cliente INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL UNIQUE,
    email varchar(100) NOT NULL UNIQUE,
	cidade VARCHAR(100),
    data_cadastro DATE NOT NULL DEFAULT (CURRENT_DATE)
);

CREATE TABLE produtos (
	id_produto INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    categoria VARCHAR(100) NOT NULL,
    preco DECIMAL CHECK (preco > 0),
    estoque INT NOT NULL CHECK (estoque >= 0),
    ativo BOOLEAN DEFAULT TRUE
);
    
CREATE TABLE vendas (
    id_venda INT AUTO_INCREMENT PRIMARY KEY,
    id_cliente INT NOT NULL,
    id_produto INT NOT NULL,
    quantidade INT NOT NULL,
    data_venda DATE NOT NULL DEFAULT (CURRENT_DATE),
    FOREIGN KEY (id_cliente) REFERENCES clientes(id_cliente),
    FOREIGN KEY (id_produto) REFERENCES produtos(id_produto),
    CHECK (quantidade > 0)
);

DESCRIBE clientes;
DESCRIBE produtos;
DESCRIBE vendas;

-- 7. Etapa 3 - Laboratório de erros: testando as constraints (Fiz essa etapa depois de ter inserido os dados para testar.)

-- A) Tentar inserir uma PRIMARY KEY já existente. 
SELECT * FROM clientes;
INSERT INTO clientes (id_cliente, nome, email, cidade)
VALUES (1, 'Cliente Teste', 'teste1@gmail.com', 'Guaramirim');

-- B) Inserir NULL em um campo definido como NOT NULL. 
INSERT INTO clientes (nome, email, cidade)
VALUES (NULL, 'teste2@gmail.com', 'Joinville');

-- c) Repetir um e-mail protegido por UNIQUE. 
SELECT * FROM clientes;
INSERT INTO clientes (nome, email, cidade)
VALUES ('Outro Cliente', 'joao@gmail.com', 'Blumenau');

-- D) Inserir preço zero ou estoque negativo em coluna protegida por CHECK. 
INSERT INTO produtos (nome, categoria, preco, estoque)
VALUES ('Produto Teste 1', 'Acessórios', 0, 10);

-- E) Cadastrar venda com id_cliente ou id_produto inexistente. 
INSERT INTO vendas (id_cliente, id_produto, quantidade)
VALUES (999, 1, 2);

-- 8. Etapa 4 - Inserção de dados para testes 
-- INSERINDO DADOS NAS TABELAS. 
INSERT INTO clientes (nome, email, cidade)
VALUES
('João Silva', 'joao@gmail.com', 'Guaramirim'),
('Maria Santos', 'maria@gmail.com', 'Joinville'),
('Carlos Oliveira', 'carlos@gmail.com', 'Jaraguá do Sul'),
('Ana Souza', 'ana@gmail.com', 'Blumenau'),
('Pedro Costa', 'pedro@gmail.com', 'Guaramirim'),
('Lucas Pereira', 'lucas@gmail.com', 'Joinville'),
('Juliana Alves', 'juliana@gmail.com', 'Blumenau'),
('Rafael Martins', 'rafael@gmail.com', 'Florianópolis'),
('Camila Rocha', 'camila@gmail.com', 'Jaraguá do Sul'),
('Bruno Ferreira', 'bruno@gmail.com', 'Florianópolis');

INSERT INTO produtos (nome, categoria, preco, estoque)
VALUES
('Notebook Lenovo IdeaPad', 'Notebook', 3299, 15),
('Notebook Acer Aspire', 'Notebook', 3899, 8),
('Mouse Logitech', 'Periféricos', 89, 30),
('Teclado Mecânico Redragon', 'Periféricos', 249, 18),
('Monitor LG 24"', 'Periféricos', 899, 12),
('Memória RAM 16GB', 'Componentes', 329, 25),
('SSD 1TB Kingston', 'Armazenamento', 459, 20),
('HD Externo 2TB', 'Armazenamento', 599, 10),
('Pen Drive 128GB', 'Armazenamento', 79, 40),
('Webcam Full HD', 'Acessórios', 199, 16),
('Headset Gamer', 'Acessórios', 159, 22),
('Adaptador USB-C', 'Acessórios', 69, 35);

INSERT INTO vendas (id_cliente, id_produto, quantidade, data_venda)
VALUES
(1, 3, 2, '2026-08-20'),
(2, 1, 1, '2026-08-21'),
(3, 7, 2, '2026-08-22'),
(4, 4, 1, '2026-08-23'),
(5, 9, 3, '2026-08-25'),
(6, 2, 1, '2026-08-26'),
(7, 10, 2, '2026-08-27'),
(8, 6, 4, '2026-08-28'),
(9, 5, 1, '2026-08-30'),
(10, 11, 2, '2026-09-01'),
(1, 8, 1, '2026-09-03'),
(3, 12, 5, '2026-09-05');



-- 9. Etapa 5 - Investigação com funções de agregação 

SELECT min(preco) as menor_preco FROM produtos;

SELECT max(preco) as maior_preco FROM produtos;

SELECT COUNT(id_produto) as qtde_produtos FROM produtos;

SELECT SUM(preco) as soma_precos FROM produtos;

SELECT avg(preco) as preco_medio FROM produtos;

SELECT count(id_cliente) as qtde_clientes FROM clientes;

SELECT AVG(estoque) as media_estoque FROM produtos;

SELECT SUM(quantidade) AS total_unidades_vendidas
FROM vendas;


-- 10. Etapa 6 - Consultas com filtros e operadores 

-- 1. Localize todos os clientes cujo nome começa com a letra A. Utilize LIKE e o wildcard adequado. 
SELECT * 
FROM clientes
WHERE nome LIKE 'A%';
 
-- 2. Localize produtos cujo nome contém a palavra ou sequência "SSD" em qualquer posição. 
SELECT * 
FROM produtos
WHERE nome LIKE '%SSD%';

-- 3. Utilize o wildcard _ em uma consulta criada por você. Explique qual posição de caractere o símbolo está substituindo. 

SELECT *
FROM produtos
WHERE nome LIKE 'Mouse ________';

-- 4. Mostre somente os produtos pertencentes a três categorias escolhidas por você utilizando IN. 

SELECT *
FROM produtos
WHERE categoria IN ('Notebook', 'Periféricos', 'Acessórios');

-- 5. Liste produtos com preço entre R$ 100,00 e R$ 500,00 utilizando BETWEEN. 

SELECT *
FROM produtos
WHERE preco BETWEEN 100 AND 500;

-- 6. Localize vendas realizadas em um intervalo de datas definido por você. 

SELECT * 
FROM vendas
WHERE data_venda BETWEEN '2026-08-20' AND '2026-08-30';

-- 7. Crie uma consulta utilizando NOT LIKE ou NOT IN e explique que conjunto de registros foi excluído do resultado. 
SELECT *
FROM produtos
WHERE categoria NOT IN ('Notebook', 'Periféricos', 'Acessórios');
-- Aqui mostram os produtos que não pertecem a essas categorias ('Notebook', 'Periféricos', 'Acessórios').

--  8. Compare duas consultas equivalentes: uma utilizando vários OR e outra utilizando IN. Qual delas ficou mais legível? 

SELECT *
FROM produtos
WHERE categoria = 'Notebook' OR categoria = 'Periféricos' OR categoria = 'Acessórios';

SELECT * 
FROM produtos
WHERE categoria IN  ('Notebook', 'Periféricos', 'Acessórios');

-- Conclusão da comparação entre OR e IN:

-- Conclui que fazendo a consulta com IN é uma forma mais prática de efetuar o código e de fácil leitura.