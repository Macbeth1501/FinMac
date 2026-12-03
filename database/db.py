import sqlite3
from config import DB_PATH, SCHEMA_PATH

def get_connection():
    print("Connection Succesfull")
    return sqlite3.connect(DB_PATH)

#run this once to initiliaze the whole DB
def initialize_db(conn: sqlite3.Connection):
    with open (SCHEMA_PATH, "r") as file:
        sql_script = file.read()
    conn.executescript(sql_script)
    conn.commit()
    conn.close()
    print("Database initialized successfully!")

def list_all_tables (conn: sqlite3.Connection) :
    cursor = conn.execute ("""
        SELECT name FROM sqlite_master WHERE type = 'table' AND name NOT LIKE 'sqlite_%'
    """)
    rows = cursor.fetchall()
    for row in rows:
        print(row[0])

def print_table_contents ( conn: sqlite3.Connection, table_name : str):
    cursor = conn.execute(f"""
        SELECT * FROM {table_name}
    """)
    rows = cursor.fetchall()

    for row in rows:
        print(row)

def create_table_banks(conn: sqlite3.Connection):

    cursor = conn.execute("""
        SELECT name FROM sqlite_master
        WHERE type = 'table' AND name = ?
    """, ("banks",))

    if cursor.fetchone():
        print("Banks Table already exists")
    else:
        conn.execute("""
            CREATE TABLE banks (
                bank_id INTEGER PRIMARY KEY AUTOINCREMENT,
                bank_name TEXT NOT NULL UNIQUE
            )
        """)

        conn.commit()
        print("banks Table created successfully")

def insert_into_banks (conn: sqlite3.Connection, bank_name:str ) :

    cursor = conn.execute(
        "SELECT * FROM banks WHERE bank_name = ?", 
        (bank_name,)
        )
    
    if cursor.fetchone():
        print(f"{bank_name} already exists in the Bank Table") 
    else :
        conn.execute("INSERT INTO banks (bank_name) VALUES (?)", (bank_name, ))
        print(f"Inserted {bank_name} in Banks Table")
        conn.commit()

def delete_from_banks(conn: sqlite3.Connection, bank_name: str):

    cursor = conn.execute(
        "DELETE FROM banks WHERE bank_name = ?",
        (bank_name,)
    )

    if cursor.rowcount == 0:
        print(f"{bank_name} does not exist in the Bank Table")
    else:
        print(f"Deleted {bank_name} from Banks Table")

    conn.commit()



