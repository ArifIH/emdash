from db import get_conn

conn = get_conn()
cur = conn.cursor()

cur.execute("DELETE FROM kpis")
cur.execute("DELETE FROM uploads")

conn.commit()
conn.close()

print("Database dibersihkan")
