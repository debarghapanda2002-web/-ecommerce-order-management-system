import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Debargha@123",
    database="ecommerce_db"
)

cursor = conn.cursor()