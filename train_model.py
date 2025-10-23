import pandas as pd
from sklearn.linear_model import LinearRegression
import pickle
import os

os.makedirs("model", exist_ok=True)

df = pd.read_csv("data/houses.csv")
X = df[["area", "rooms", "bathrooms"]]
y = df["price"]

model = LinearRegression()
model.fit(X, y)

with open("model/model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Modelo treinado e salvo em model/model.pkl")