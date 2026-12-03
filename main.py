from database.db import get_connection, initialize_db,list_all_tables, insert_into_banks, create_table_banks, delete_from_banks, print_table_contents

conn = get_connection()

#initialize_db(conn)
list_all_tables(conn)
create_table_banks(conn)
#insert_into_banks(conn, "IndusInd")
#delete_from_banks(conn,"PNB")
print_table_contents(conn, "banks")





