from mysql.connector import connect


def executar(): 
    # listar_categorias()
    # criar_categoria()
    apagar_categoria()
    # editar_categoria()
    print("obrigado")


def criar_categoria():
   nome = input("Digite o nome da categoria: ")
   print("Abrindo conexão com banco de dados ")

 # Abrir a conexão com banco de dados 
   conexao = connect(
       host = "127.0.0.1",
       port = "3306",
       user = "root",
       password= "adimn",
       database="mercado",
   )

 # Criando um cursor para poder exercutar um BD
   cursor = conexao.cursor()
 # Definir qual comando seráa executado
   sql = "INSERT INTO categorias (nome) VALUES (%s)"
   dados = (nome,)
   cursor.execute(sql, dados)
 # Confirmar o comando (concretizar o comando de insert)
   conexao.commit()

 # Fechar a conexão com banco de dados do cursor
   cursor.close()

   print("Categoria criada com sucesso")


#    py -m venv env 
#    .\env\Scripts\activate 
#    pip .install -r requeriment 
# py main.py

def listar_categorias(): 
     print("Abrindo conexão coom bd")
     conexao = connect(
        host="127.0.0.1",
        port="3306",
        user="root",
        password = "adimn",
        database= "mercado",
    )
     
     cursor = conexao.cursor()

     cursor.execute("SELECT id, nome FROM categorias")

     registros = cursor.fetchall()

     cursor.close()
     cursor.close()

     for registro in registros:
         id = registro[0]
         nome = registro[1]
         print("ID:", id, "\tNOME :", nome)


def editar_categoria():
    listar_categorias()

    id = input("Digite o id que deseja editar: ")
    nome = input("digite o novo nome: ")

    conexao = connect(
        host="127.0.0.1",
        port="3306",
        user="root",
        password = "adimn",
        database= "mercado",
    )


    cursor = conexao.cursor()

    sql = "UPDATE categorias Set nome = %s WHERE id = %s"
    dados = (nome,id)

    cursor.execute(sql,dados)

    conexao.commit()

    cursor.close()

    conexao.close()

    print("Categoria alterada com sucesso")



def apagar_categoria():
    listar_categorias()

    id = input("digite o id que deseja apagar: ")

    print("Abrindo conexão coom bd")
    conexao = connect(
        host="127.0.0.1",
        port="3306",
        user="root",
        password = "adimn",
        database= "mercado",
    )
   
    print("Conexão aberta com sucesso")
    cursor  = conexao.cursor()


    print("Apagando categoria")
    sql = "DELETE FROM categorias WHERE id = %s"
    dados = (id,)
    cursor.execute(sql,dados)

    conexao.commit()

    linhas_afetadas = cursor.rowcount
    if linhas_afetadas == 0:
        print("ID informado inexistente, tente novamente")
    else: 
        print("Categoria apagada com sucesso")

    cursor.close()
    conexao.close()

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
