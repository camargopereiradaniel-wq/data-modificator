import sqlite3
conexão = sqlite3.connect('database.db')
cursor = conexão.cursor()
cursor.execute('''CREATE TABLE IF NOT EXISTS produtos(id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT, nome TEXT NOT NULL UNIQUE,
                quantidade NUMBER NOT NULL, preço FLOAT NOT NULL) ''')
#cursor.execute(''' INSERT INTO produtos(nome,quantidade,preço) VALUES('cement',450,60.9),('screwdriver',600,30.5),('pvc pipe',300,45.00)''')
#sql_query = "UPDATE produtos SET nome  = ? WHERE nome = ?"
#cursor.execute(sql_query,('cement', 'cimento'))
#cursor.execute(sql_query,('screwdriver', 'chave de fenda'))
#cursor.execute(sql_query,('pvc pipe', 'cano de pvc'))
#cursor.execute(sql_query,('handsaw', 'serrote'))
#cursor.execute('''ALTER TABLE produtos RENAME COLUMN nome TO name''')
#cursor.execute('''ALTER TABLE produtos RENAME COLUMN quantidade TO quantity''')
#cursor.execute('''ALTER TABLE produtos RENAME COLUMN preço TO price''')

def modify_storage():
 while True:
  cursor.execute(''' SELECT * FROM produtos''')
  info = cursor.fetchall()
  product_list = []
  for product in info:
    print(product[0],product[1],product[2],product[3])
    print(8*'---')
  print(f'Choice what do you need do right now\n1 modify the characters of the storage\n2 add a new product\n3 to skip')
  choice = int(input())
  match choice:
   case 1:
     for product in info:
        print(product[0],product[1])
        print(8*'---')
        product_list.append(product[0])
     print(product_list[0:])
     choice2 = int(input('which product do you need modify (enter the id):'))
     if choice2 in product_list[0:]:
        print(f'update the quantity:1\nupdate the price: 2')
        choice3 = int(input())
        match choice3:
         case 1:
             quantity = int(input('update the quantity:'))
             sql_query = "UPDATE produtos SET quantidade = ? WHERE id = ?"
             cursor.execute(sql_query,(quantity,choice2))
         case 2:
             price = float(input('update the price:'))
             sql_query = "UPDATE produtos SET preço = ? WHERE id = ?"
             cursor.execute(sql_query,(price,choice2))
   case 2:
      name = input('enter the name:')
      quantity = int(input('enter the quantity:'))
      price = float(input('enter the price:'))
      sql_query = "INSERT INTO produtos(nome,quantidade,preço) VALUES(?,?,?)"
      cursor.execute(sql_query,(name,quantity,price))
   case 3:
      break
modify_storage()
conexão.commit()