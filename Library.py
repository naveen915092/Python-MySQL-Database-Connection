import mysql.connector
from mysql.connector import Error

def get_connection():
    try:
        connection = mysql.connector.connect(
            host = "localhost",
            port = 3306,
            database = "session_eight",
            user = "root",
            password = "Naveen@2026"

        )
        if connection.is_connected():
            print("Connection established successfully")
            return connection
    except Error as e:
        print("Error white acquiring connection", e)
        return None

def closeConnection(connection,cursor = None):
    if cursor:
        cursor.close()

        if connection and connection.is_connected():
            connection.close()
            print("Connection closed successfully")

if __name__== "__main__":
            connection = get_connection()

            if connection:
                closeConnection(connection)

