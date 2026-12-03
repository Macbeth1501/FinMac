import sqlite3
from config import DB_PATH, SCHEMA_PATH

def get_connection():
    print("Connection Succesfull")
    return sqlite3.connect(DB_PATH)

#run this once to initiliaze the whole DB
def initialize_db(conn: get_connection):
    with open (SCHEMA_PATH, "r") as file:
        sql_script = file.read()
    conn.executescript(sql_script)
    conn.commit()
    conn.close()
    print("Database initialized successfully!")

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

