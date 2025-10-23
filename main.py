from fastapi import FastAPI
from pydantic import BaseModel
import pickle
import numpy as np
import sqlite3
from datetime import datetime
import pandas as pd

app = FastAPI(title="API Previsão Imóveis")

# carrega modelo
with open("model/model.pkl", "rb") as f:
    model = pickle.load(f)

DB_PATH = "db.sqlite3"

class House(BaseModel):
    area: float
    rooms: int
    bathrooms: int

def insert_prediction(area, rooms, bathrooms, price):
    conn = sqlite3.connect(DB_PATH, detect_types=sqlite3.PARSE_DECLTYPES)
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO predictions (area, rooms, bathrooms, predicted_price, ts) VALUES (?, ?, ?, ?, ?)",
        (area, rooms, bathrooms, float(price), datetime.utcnow().isoformat())
    )
    conn.commit()
    conn.close()

@app.post("/predict")
def predict(house: House):
    X = np.array([[house.area, house.rooms, house.bathrooms]])
    price = model.predict(X)[0]
    insert_prediction(house.area, house.rooms, house.bathrooms, price)
    return {"predicted_price": round(float(price), 2)}

@app.get("/history")
def history(limit: int = 100):
    # usa pandas para ler e transformar
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query(f"SELECT * FROM predictions ORDER BY id DESC LIMIT {limit}", conn)
    conn.close()
    # converte tipos e retorna
    return {"count": len(df), "rows": df.to_dict(orient="records")}

@app.get("/stats")
def stats():
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query("SELECT * FROM predictions", conn)
    conn.close()
    if df.empty:
        return {"count": 0}
    summary = {
        "count": len(df),
        "mean_price": float(df["predicted_price"].mean()),
        "min_price": float(df["predicted_price"].min()),
        "max_price": float(df["predicted_price"].max())
    }
    return summary
