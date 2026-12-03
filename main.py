from database.db import get_connection, initialize_db, insert_into_banks, create_table_banks

conn = get_connection()

#initialize_db(conn)
create_table_banks(conn)
insert_into_banks(conn, "IndusInd")





