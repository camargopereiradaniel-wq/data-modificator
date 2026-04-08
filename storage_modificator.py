import sqlite3
conexão = sqlite3.connect('database.db')
cursor = conexão.cursor()
cursor.execute('''CREATE TABLE IF NOT EXISTS produtos(id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT, nome TEXT NOT NULL UNIQUE,
                quantidade NUMBER NOT NULL, preço FLOAT NOT NULL) ''')
#cursor.execute(''' INSERT INTO produtos(nome,quantidade,preço) VALUES('cimento',450,60.9),('chave de fenda',600,30.5),('cano de pvc',300,45.00)''')
def modify_storage():
 while True:
  cursor.execute(''' SELECT * FROM produtos''')
  info = cursor.fetchall()
  product_list = []
  for product in info:
    print(product[0],product[1],product[2],product[3])
    print(8*'---')
  print(f'Escolha o que deseja modificar no estoque\n1 para modificar algum aspecto do produto\n2 para adicionar algum produto\n3 para sair')
  choice = int(input())
  match choice:
   case 1:
     for product in info:
        print(product[0],product[1])
        print(8*'---')
        product_list.append(product[0])
     print(product_list[0:])
     choice2 = int(input('qual produto você deseja atualizar os valores (digite o id):'))
     if choice2 in product_list[0:]:
        print(f'atualizar quantidade:1\natualizar preço: 2')
        choice3 = int(input())
        match choice3:
         case 1:
             quantity = int(input('digite a quantidade atualizada:'))
             sql_query = "UPDATE produtos SET quantidade = ? WHERE id = ?"
             cursor.execute(sql_query,(quantity,choice2))
         case 2:
             price = float(input('digite o preço atualizado:'))
             sql_query = "UPDATE produtos SET preço = ? WHERE id = ?"
             cursor.execute(sql_query,(price,choice2))
   case 2:
      name = input('digite o nome do produto:')
      quantity = int(input('digite a quantidade desse produto:'))
      price = float(input('digite o preço desse produto:'))
      sql_query = "INSERT INTO produtos(nome,quantidade,preço) VALUES(?,?,?)"
      cursor.execute(sql_query,(name,quantity,price))
   case 3:
      break
modify_storage()
conexão.commit()