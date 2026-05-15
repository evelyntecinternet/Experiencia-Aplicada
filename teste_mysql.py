import pymysql

try:

    conexao = pymysql.connect(
        host="127.0.0.1",
        port=3307,
        user="root",
        password="123456",
        database="escola"
    )

    print("CONECTADO!")

except Exception as e:

    print("ERRO:")
    print(e)