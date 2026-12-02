import sqlite3
from config import DB_PATH, SCHEMA_PATH

def get_connection():
    return sqlite3.connect(DB_PATH)

def initialize_db():
    conn = get_connection()
    with open (SCHEMA_PATH, "r") as file:
        sql_script = file.read()
    conn.executescript(sql_script)
    conn.commit()
    conn.close()
    print("Database initialized successfully!")

def insert_into_banks ( bank_name:str ) :
    conn = get_connection()
    c = conn.cursor()

    
    c.execute("INSERT INTO banks (bank_name) VALUES (?)", (bank_name, ))
    print(f"Inserted {bank_name} in Banks Table")

    conn.commit()
    conn.close

