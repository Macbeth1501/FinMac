import sqlite3
from config import DB_PATH, SCHEMA_PATH

def get_connection():
    print("\nConnection Succesfull")
    return sqlite3.connect(DB_PATH)

#run this once to initiliaze the whole DB
def initialize_db(conn: sqlite3.Connection):
    with open (SCHEMA_PATH, "r") as file:
        sql_script = file.read()
    conn.executescript(sql_script)
    conn.commit()
    print("\nDatabase initialized successfully!")

def list_all_tables (conn: sqlite3.Connection) :
    print("\nFollowing is the list of all the tables present in the DB: ")
    cursor = conn.execute ("""
        SELECT name FROM sqlite_master WHERE type = 'table' AND name NOT LIKE 'sqlite_%'
    """)
    rows = cursor.fetchall()
    for row in rows:
        print(row[0])

def check_table_exists(conn: sqlite3.Connection, table_name : str):
    cursor = conn.execute("""
            SELECT name FROM sqlite_master
            WHERE type = 'table' AND name = ?
        """, (table_name,))
    return cursor.fetchone() is not None
    

def print_table_contents(conn: sqlite3.Connection, table_name: str):

    if not check_table_exists(conn, table_name):
        print(f"\nTable '{table_name}' does not exist")
        return

    print(f"\nContents of {table_name}:")

    cursor = conn.execute(f"SELECT * FROM {table_name}")

    for row in cursor.fetchall():
        print(row)

# Banks Module
def create_table_banks(conn: sqlite3.Connection):

    if check_table_exists(conn, "banks" ):
        print("\nBanks Table already exists")
    else:
        conn.execute("""
            CREATE TABLE banks (
                bank_id INTEGER PRIMARY KEY AUTOINCREMENT,
                bank_name TEXT NOT NULL UNIQUE
            )
        """)

        conn.commit()
        print("\nbanks Table created successfully")

def insert_into_banks (conn: sqlite3.Connection, bank_name:str ) :

    cursor = conn.execute(
        "SELECT * FROM banks WHERE bank_name = ?", 
        (bank_name,)
        )
    
    if cursor.fetchone():
        print(f"\n{bank_name} already exists in the Bank Table") 
    else :
        conn.execute("INSERT INTO banks (bank_name) VALUES (?)", (bank_name, ))
        print(f"\nInserted {bank_name} in Banks Table")
        conn.commit()

def delete_from_banks(conn: sqlite3.Connection, bank_name: str):

    cursor = conn.execute(
        "DELETE FROM banks WHERE bank_name = ?",
        (bank_name,)
    )

    if cursor.rowcount == 0:
        print(f"\n{bank_name} does not exist in the Bank Table")
    else:
        print(f"\nDeleted {bank_name} from Banks Table")

    conn.commit()

# Spending Group Type

def create_table_spend_grp_type(conn: sqlite3.Connection):

    if check_table_exists(conn, "spend_grp_type"):
        print("\nSpending Group Table already exists")
    else:
        conn.execute("""
            CREATE TABLE spend_grp_type (
                spend_grp_id INTEGER PRIMARY KEY AUTOINCREMENT,
                spend_grp_name TEXT NOT NULL UNIQUE
            )
        """)

        conn.commit()
        print("\nSpending Group Table created successfully")

def insert_into_spend_grp_type (conn: sqlite3.Connection, spend_grp_name:str ) :

    cursor = conn.execute(
        "SELECT * FROM spend_grp_type WHERE spend_grp_name = ?", 
        (spend_grp_name,)
        )
    
    if cursor.fetchone():
        print(f"\n{spend_grp_name} already exists in the Spend Group Type Table") 
    else :
        conn.execute("INSERT INTO spend_grp_type (spend_grp_name) VALUES (?)", (spend_grp_name, ))
        print(f"\nInserted {spend_grp_name} in Spend Group Type Table")
        conn.commit()

