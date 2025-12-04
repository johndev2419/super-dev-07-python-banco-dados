drop database if exists biblioteca;
create database biblioteca;
use biblioteca;

create table livros(
id int auto_increment primary key,
titulo varchar(225),
autor VARCHAR(255) NOT NULL,
preco DECIMAL(10,2) NOT NULL,
isbn VARCHAR(50) NOT NULL,
descricao TEXT

);
insert into livros (titulo, autor, preco, isbn, descricao) values ('Harry Potter', 'john', 20, 'lb', 'bruxinho' ); 
 
select id, titulo, autor, preco, isbn, descricao from livros; 




