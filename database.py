import mysql.connector

db = mysql.connector.connect(
    host='localhost',
    user='root',
    password='Sql@1234',
    database='notes_management'
)
cursor = db.cursor()