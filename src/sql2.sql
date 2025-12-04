drop database if exists biblioteca;
create database biblioteca;
use biblioteca;

create table livros(
id int auto_increment primary key,
titulo varchar(225) 

);
insert into livros (titulo) values ('Harry Potter'); 



