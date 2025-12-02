import mysql.connector

def get_connection():
    connection = mysql.connector.connect(
        host="localhost",      
        port=3308,             
        user="root",
        password="root",
        database="ganados"
    )
    return connection