from database.db import *

conn = get_connection()

try:
    #initialize_db(conn)

    #create_table_banks(conn)
    #insert_into_banks(conn, "Cash")
    #delete_from_banks(conn,"PNB")

    #create_table_spend_grp_type(conn)
    #insert_into_spend_grp_type(conn, "Permanent Savings")
    

    print_table_contents(conn, "spend_grp_type")
    list_all_tables(conn)

finally:
    print("\n")
    conn.close()





