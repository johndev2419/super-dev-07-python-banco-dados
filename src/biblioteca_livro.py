from src.repositorios import biblioteca_livro_repositorios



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
  # listar_livros()
  # cadastrar_livro()
  apagar_livros()
  # editar_livros()



def cadastrar_livro():
  titulo = input("Digite o titulo do livro: ")
  autor = input("Digite o autor: ")
  preco = input("Digite o preço: ")
  isbn = input("Digite o ISBN: ")
  descricao = input("Digite a descrição: ")

  

  biblioteca_livro_repositorios.cadastrar(titulo, autor, preco, isbn, descricao)

  print("Livro cadastrado com sucesso !")
 


def listar_livros(): 
   registros = biblioteca_livro_repositorios.obter_todos()

   print("\nLISTA DE LIVROS: ")
   for r in registros:
     id= r["id"]
     titulo = r["titulo"]
     autor = r["autor"]
     preco = r["preco"]
     isbn = r["isbn"]
     descricao = r["descricao"]
     
     print("ID: ",id, "\tTITULO: ", titulo , "\tAUTOR: ",autor, "\tPREÇO: R$",
      preco, "\tISBN: ",isbn, "\tDESCRIÇÃO: ",descricao)



def editar_livros():
    listar_livros()

    id_livros = input("Digite o ID do livro que deseja editar: ")

    titulo = input("Digite o novo titulo: ")
    autor = input("Digite o novo autor: ")

    preco = input("Digite o novo preço: ").replace(",", ".")
    try:
        preco = float(preco)
    except ValueError:
        print("Preço inválido!")
        return

    isbn = input("Digite o novo isbn: ")
    descricao = input("Digite a nova descrição: ")

    linhas = biblioteca_livro_repositorios.editar(id_livros, titulo, autor, preco, isbn, descricao)

    if linhas == 0:
        print("ID inexistente! Nenhum livro alterado")
    else:
        print("Livro alterado com sucesso!")



def apagar_livros():
  listar_livros()

  id_livro = input("Digite o ID do livro que deseja apagar: ")

  
  linhas_afetadas = biblioteca_livro_repositorios.apagar(id_livro)
  if linhas_afetadas == 0 :
   print("ID informado não existente! Nada foi apagado.")
  else : 
    print("Livros apagados com sucesso!")

  


