import mysql.connector

host = "localhost"
user = "root"
password = ""
database = "scraper"

def create_database(name_database):
    try:
        conexao = mysql.connector.connect(
            host = host,
            user = user,
            password = password,
        )
        cursor = conexao.cursor()

        comando = f"CREATE DATABASE IF NOT EXISTS {name_database} CHARSET = utf8mb4 COLLATE = utf8mb4_general_ci;"
        
        cursor.execute(comando)
        conexao.commit()
        print(f"database {name_database} criada com sucesso!")
    except mysql.connector.Error as e:
        print(f"Error:{e}")
    finally:
        cursor.close()
        conexao.close()


def  create_table(name_table):
    try:
        conexao = mysql.connector.connect(
            host = host,
            user = user,
            password = password,
            database = database,
        )
        cursor = conexao.cursor()

        comando = f"CREATE TABLE IF NOT EXISTS {name_table}(id int auto_increment not null, Title varchar(30) not null, Price float not null, primary key(id)) ENGINE = InnoDB CHARSET = utf8mb4;"

        cursor.execute(comando)
        conexao.commit()
        print(f"tabela {name_table} criada com sucesso!")
    except mysql.connector.Error as e:
        print(f"Erro:{e}") 
    finally:
        cursor.close()
        conexao.close()


def inserir_na_tabela(Title_inserir, Price_inserir):
    try:
        conexao = mysql.connector.connect(
            host = host,
            user = user,
            password = password,
            database = database,
        )
        cursor = conexao.cursor()
        
        comando = f"insert into dados (Title, Price) values ('{Title_inserir}', {Price_inserir});"

        cursor.execute(comando)
        conexao.commit()
        print(f"o {Title_inserir} com o preço {Price_inserir} foi inserido com sucesso na tabela")
    except mysql.connector.Error as e:
        print(f"Erro:{e}")
    finally:
        cursor.close()
        conexao.close()


def deletar_database(name_database):
    try:
        conexao = mysql.connector.connect(
            host = host,
            user = user,
            password = password,
        )
        cursor = conexao.cursor()
        
        comando = f"drop database {name_database};"

        cursor.execute(comando)
        conexao.commit()
        print(f"a tabela {name_database} foi deletada com sucesso!")
    except mysql.connector.Error as e:
        print(f"Error:{e}")
    finally:
        cursor.close()
        conexao.close()

def visualisar_table(name_table):
    try:
        conexao = mysql.connector.connect(
            host = host,
            user = user,
            password = password,
            database = database,
        )
        cursor = conexao.cursor()

        comando = f"select * from {name_table}"

        cursor.execute(comando)
        print(cursor.fetchall())
    except mysql.connector.Error as e:
        print(f"Error:{e}")
    finally:
        cursor.close()
        conexao.close()


