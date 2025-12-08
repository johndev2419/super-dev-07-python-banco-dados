
from src.repositorios import mercado_categoria_repositorio


def executar(): 
    listar_categorias()
    criar_categoria()
    apagar_categoria()
    editar_categoria()
    print("obrigado")


def criar_categoria():
   nome = input("Digite o nome da categoria: ")
   print("Abrindo conexão com banco de dados ")

   mercado_categoria_repositorio.cadastrar(nome)

   print("Categoria criada com sucesso")


#    py -m venv env 
#    .\env\Scripts\activate 
#    pip .install -r requeriment 
# py main.py

def listar_categorias(): 
     categorias = mercado_categoria_repositorio.obter_todos()
    

     for categoria in categorias:
         id = categoria["id"]
         nome = categoria["nome"]
         print("ID:", id, "\tNOME :", nome)


def editar_categoria():
    listar_categorias()

    id = input("Digite o id que deseja editar: ")
    nome = input("digite o novo nome: ")

    mercado_categoria_repositorio.editar(id, nome)

    print("Categoria alterada com sucesso")



def apagar_categoria():
    listar_categorias()

    id = input("digite o id que deseja apagar: ")


    linhas_afetadas = mercado_categoria_repositorio.apagar(id)
    if linhas_afetadas == 0:
        print("ID informado inexistente, tente novamente")
    else: 
        print("Categoria apagada com sucesso")

    

    



# 1.   MYSQL : criar um novo banco de dados de biblioteca 
#      MYSQL : criar uma tabela de livros com id e titulo 

# 2.   criar um arquivo src/biblioteca_livro.py
#      criar a funcão de cadastro
#      executar o select na tabela de livros

#  3.  Criar a função de apagar
#      executar o select na tabela de livros 
# 
#  4.  Criar a função de editar 
#      executar o select na tabela de livros 
#
#  5.  Criar a função de listar 
#      executar o select na tabela 
#

# 6. MYSQL: Alterar a tabela de livros (commit github)
# 7. Modificar o create (commit git)
# 8. modificar update ""
# 9. modificar list ""
#10. Mysql: Alterar a tabela adicionado a autor, preco, isbn, descricao (TEXT)
# salvr o arquivo .sql dentro do projeto (commit github)
# 11. Modificar o create 
# 12. modificar o update
# 13. modificar o list(commit github)
#
#
#
# 
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
