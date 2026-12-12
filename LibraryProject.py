from Library_db import get_connection, closeConnection

def fetch_users():
    connection = get_connection()

    if connection is None:
        print("Failed to Establish connection")
        return
    cursor = None

    try:
        cursor = connection.cursor()
        query = "Update book SET book_name = 'python programming' WHERE book_id = 1001"
        cursor.execute(query)
        connection.commit()
        
        print("Book Details updated successfully")

        # Updated book details display
        cursor.execute("select * from book where book_id = 1001")
        rows = cursor.fetchall()

    
        for row in rows:
         print(row)

         cursor.close()

    except Exception as e:
        print("Error occurred:", e)

    finally:
        closeConnection(connection)   
        
fetch_users()  
