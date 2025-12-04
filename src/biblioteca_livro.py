from mysql.connector import connect


# def conectar(): 
#  conexao = connect(
#        host = "127.0.0.1",
#        port = "3306",
#        user = "root",
#        password= "adimn",
#        database="biblioteca",
#    )
#  cursor = conexao.cursor()





def exercutar(): 
  listar_livros()
  cadastrar_livro()
  apagar_livros()
  editar_livros()



def cadastrar_livro():
  titulo = input("Digite o titulo do livro: ")
  print("Abrindo conexão com o banco de dados...")

  conexao = connect(
       host = "127.0.0.1",
       port = "3306",
       user = "root",
       password= "adimn",
       database="biblioteca",
   )
  
  cursor = conexao.cursor()

  sql = "INSERT INTO livros (titulo) VALUES (%s)"
  dados = (titulo,)
  cursor.execute(sql, dados)

  conexao.commit()
  cursor.close()
  conexao.close()

  print("Livro cadastrado com sucesso !")


def listar_livros(): 
   conexao = connect(
       host = "127.0.0.1",
       port = "3306",
       user = "root",
       password= "adimn",
       database="biblioteca",
   )
   cursor = conexao.cursor()
   cursor.execute("SELECT id, titulo FROM livros")

   registros = cursor.fetchall()

   cursor.close()
   conexao.close()

   print("\nLISTA DE LIVROS: ")
   for r in registros:
     id = r[0]
     titulo= r[1]
     print("ID: ",id, "\tTITULO: ", titulo)



def editar_livros():
  listar_livros()

  id_livros= input("Digite o ID do livro que deseja editar: ")
  titulo = input("Digite o novo titulo: ")
  conexao = connect(
       host = "127.0.0.1",
       port = "3306",
       user = "root",
       password= "adimn",
       database="biblioteca",
   )
  cursor = conexao.cursor()

  sql = "UPDATE livros SET  titulo = %s WHERE id = %s"
  dados = (titulo,id_livros)

  cursor.execute(sql, dados)
  conexao.commit()

  linhas = cursor.rowcount

  cursor.close()
  cursor.close()

  if linhas == 0:
    print("ID inexistente! Nenhum livro alterado")
  else:
    print("Livro alterado com sucesso!")



def apagar_livros():
  listar_livros()

  id_livro = input("Digite o ID do livro que deseja apagar: ")

  conexao = connect(
       host = "127.0.0.1",
       port = "3306",
       user = "root",
       password= "adimn",
       database="biblioteca",
   )
  
  cursor = conexao.cursor()

  sql = "DELETE FROM livros WHERE id = %s"
  dados = (id_livro,)
  cursor.execute(sql,dados)

  conexao.commit()

  linhas_afetadas = cursor.rowcount
  if linhas_afetadas == 0 :
   print("ID informado não existente! Nada foi apagado.")
  else : 
    print("Livros apagados com sucesso!")

  cursor.close()
  cursor.close()


