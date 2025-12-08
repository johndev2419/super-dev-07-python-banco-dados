drop database if exists mercado;
create database mercado;
use mercado; 

create table categorias(
	id int primary key auto_increment,
	nome varchar(100)
);

insert into categorias (nome) values ('Hortifruti'); -- id gerado 1
insert into categorias (nome) values ('Embutidos');	-- id gerado 2
select * from categorias;

-- PK -> Primary Key (Chave primária)
-- FK -> Foreign Key (Chave estrangeira) sempre está relacionada a outra Chave primária
-- FK tem que estar atrelada a um PK
create table produtos(
	id int primary key auto_increment,
	nome varchar(100),
	id_categoria int,
	
	foreign key (id_categoria) references categorias (id)
);

insert into produtos (nome, id_categoria) values ('Batatinha', 1);
insert into produtos (nome, id_categoria) values ('Calabresa', 2);
insert into produtos (nome, id_categoria) values ('Bacon', 2);
insert into produtos (nome, id_categoria) values ('Toddy', 3);


select * from produtos;




-- apartamentos => andares => blocos => condominios => empreendedoras
-- aluno, colegio, endereco, rota
-- endereco => aluno => colegio
-- rota => aluno
-- generos
-- marcas
-- 
-- endereco => bairro => cidade => estado => regiao => pais




Criar a tabela de times_futebol com as seguintes colunas
- id PK
- nome 
- faturamento_anual

Criar 5 times de futebol
Consultar os times de futebol

Criar a tabela de jogadores com as seguintes colunas
- id PK
- nome
- id_time_futebol FK

Inserir no mínimo 2 jogadores por time
Consultar os jogadores 

Ex. 2: Criar as seguintes tabelas, categorias, entradas e saídas (sitema financeiro)
- Tabela de categorias com as seguintes colunas
    - id, nome
    Criar 10 categorias

- Tabela de entradas com as seguintes colunas
    - id, id_categoria, nome e valor
    Criar 4 entradas

- Tabela de saída com as seguintes colunas
    - id, id_categoria, nome, valor, data de vencimento, status (pendente ou pago)
    Criar 5 saídas

Estado (id, nome, sigla) 2 estados
Cidade (id, nome, id_estado) 2 cidades por estado
Bairro (id, nome, id_cidade) 2 bairros por cidade
Endereco (id, numero, logradouro, complemento, id_bairro) 1 endereco por bairro

select
    produtos.id,
	produtos.nome,
    categorias.id,
	categorias.nome,
	from produtos
	inner join categorias on (produtos.id_categoria = categorias.id);

