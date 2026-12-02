import sqlite3
from config import DB_PATH

def get_connection():
    print("Connection Succesfull")
    return sqlite3.connect(DB_PATH)


def create_table_banks(conn: get_connection):
    conn.execute("""CREATE TABLE IF NOT EXISTS banks (
    bank_id INTEGER PRIMARY KEY AUTOINCREMENT,
    bank_name TEXT NOT NULL UNIQUE
    )""")
    conn.commit()
    print("TABLE Banks Created")

def insert_into_banks (conn: get_connection, bank_name:str ) :
    conn.execute("INSERT INTO banks (bank_name) VALUES (?)", (bank_name, ))
    print(f"Inserted {bank_name} in Banks Table")
    conn.commit()

