import sqlite3
import pandas as pd

conn = sqlite3.connect("db.sqlite3")
# carregar tudo
df = pd.read_sql_query("SELECT * FROM predictions ORDER BY id DESC", conn)
print(df.head(10).to_string(index=False))
# exemplo de consulta SQL com Pandas
avg_by_rooms = pd.read_sql_query(
    "SELECT rooms, AVG(predicted_price) as avg_price, COUNT(*) as cnt FROM predictions GROUP BY rooms ORDER BY rooms",
    conn
)
print("\nMédia por quartos:")
print(avg_by_rooms.to_string(index=False))
conn.close()
