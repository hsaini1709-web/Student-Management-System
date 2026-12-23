
from db_connection import create_connection

connection = create_connection()

if connection:
    print("MySQL Connection Successful!")
    connection.close()
else:
    print("MySQL Connection Failed!")
