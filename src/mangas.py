from mysql.connector import connect

def executar():
    listar_mangas()
    # cadastrar_mangas()
    # editar_mangas()


def listar_mangas():
    conexao = connect(
        host = "127.0.0.1",
        port= "3306",
        user= "root",
        password="adimn",
        database="mangas"
    
    )

    cursor = conexao.cursor()
    cursor.execute(""" SELECT id, nome, volume, autor, data_lancamento FROM mangas""")
    
    registros = cursor.fetchall()

    cursor.close()
    cursor.close()

    print("\nLISTA DE MANGÁS")
    for r in registros:
        id=r[0]
        nome = r[1]
        volume = r[2]
        autor = r[3]
        data_lanc = r[4]
        print("ID: ", id, "\tNOME: ", nome, "\tVOLUME: ",
               volume, "\tAUTOR: ", autor, 
              "\tLANÇAMENTO: ", data_lanc)
        

def cadastrar_mangas(): 
 nome = input("Digite o nome do mangá :")
 volume = input("Digite o volume: ")
 autor = input("Digite o autor: ")
 data_lanc = input("Digite a data de lançamento (AAAA-MM--DD): ")

 conexao = connect(
        host = "127.0.0.1",
        port= "3306",
        user= "root",
        password="adimn",
        database="mangas"
    
    )

 cursor = conexao.cursor()
 
 sql = """INSERT INTO mangas (nome, volume, autor, data_lancamento) VALUES ( %s, %s, %s, %s)"""
 dados = (nome, volume, autor, data_lanc )  

 cursor.execute(sql,dados)
 conexao.commit()

 cursor.close()
 cursor.close()

 print("Mangá cadastrado com sucesso!")


def editar_mangas():
  listar_mangas()

  id_manga = input("Digite o ID do mangá que deseja editar: ")

  nome = input("Digite o novo nome: ")
  volume = input("Digite o novo volume: ")
  autor = input("Digite o novo autor: ")
  data_lanc = input("Digite a nova data (AAAA-MM-DD): ")

  conexao = connect(
       host="127.0.0.1",
       port="3306",
       user="root",
       password="adimn",
       database="mangas"
  )

  cursor = conexao.cursor()

  sql = """UPDATE mangas SET nome=%s, volume=%s, autor=%s, 
           data_lancamento=%s WHERE id=%s"""
  dados = (nome, volume, autor, data_lanc, id_manga)

  cursor.execute(sql, dados)
  conexao.commit()

  linhas = cursor.rowcount

  cursor.close()
  conexao.close()

  if linhas == 0:
    print("ID inexistente! Nenhum mangá alterado.")
  else:
    print("Mangá alterado com sucesso!")


def apagar_mangas():
  listar_mangas()

  id_manga = input("Digite o ID do mangá que deseja apagar: ")

  conexao = connect(
       host="127.0.0.1",
       port="3306",
       user="root",
       password="adimn",
       database="biblioteca"
  )

  cursor = conexao.cursor()

  sql = "DELETE FROM mangas WHERE id = %s"
  dados = (id_manga,)

  cursor.execute(sql, dados)
  conexao.commit()

  linhas = cursor.rowcount

  if linhas == 0:
    print("ID informado não existente! Nada foi apagado.")
  else:
    print("Mangá apagado com sucesso!")

  cursor.close()
  conexao.close()


