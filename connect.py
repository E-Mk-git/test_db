import os
import mysql.connector
from mysql.connector import Error

# Данные из переменных окружения (Apps)
DB_HOST = os.getenv('DB_HOST', '192.168.0.34')
DB_PORT = int(os.getenv('DB_PORT', 3306))
DB_USER = os.getenv('DB_USER', 'username')
DB_PASSWORD = os.getenv('DB_PASSWORD', 'password')
DB_NAME = os.getenv('DB_NAME', 'database')

def connect_db():
    try:
        connection = mysql.connector.connect(
            host=DB_HOST,
            port=DB_PORT,
            database=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD
        )
        if connection.is_connected():
            print("Подключение к БД успешно")
            return connection
    except Error as e:
        print(f"Ошибка подключения: {e}")
        return None

def read_records(connection):
    try:
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM your_table LIMIT 10")
        records = cursor.fetchall()
        for row in records:
            print(row)
        cursor.close()
    except Error as e:
        print(f"Ошибка запроса: {e}")

if __name__ == "__main__":
    conn = connect_db()
    if conn:
        read_records(conn)
        conn.close()

