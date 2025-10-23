import sqlite3

conn = sqlite3.connect("db.sqlite3")
cur = conn.cursor()
cur.execute("""
CREATE TABLE IF NOT EXISTS predictions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    area REAL,
    rooms INTEGER,
    bathrooms INTEGER,
    predicted_price REAL,
    ts TEXT
)
""")
conn.commit()
conn.close()
print("DB inicializado: db.sqlite3")
