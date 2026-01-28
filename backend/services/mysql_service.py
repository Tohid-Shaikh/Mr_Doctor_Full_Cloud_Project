
import mysql.connector
from config import *

def get_connection():
    return mysql.connector.connect(
        host=MYSQL_HOST,
        user=MYSQL_USER,
        password=MYSQL_PASSWORD,
        database=MYSQL_DB
    )

def find_medicine(name):
    db = get_connection()
    cur = db.cursor()
    cur.execute("SELECT description FROM medicines WHERE name=%s", (name,))
    row = cur.fetchone()
    db.close()
    if row:
        return row[0]
    return None
