from database.db import get_connection, insert_into_banks, create_table_banks

conn = get_connection()
create_table_banks(conn)
insert_into_banks(conn, "Axis")





