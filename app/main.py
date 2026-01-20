import os

from fastapi import FastAPI
import pandas as pd
import joblib
from pydantic import BaseModel

app = FastAPI()

MODEL_PATH = os.path.join(os.path.dirname(__file__), "..", "house_price_model.pkl")
MODEL_PATH = os.path.abspath(MODEL_PATH)

model = joblib.load(MODEL_PATH)


class HousingInput(BaseModel):
    area: float
    bedrooms: int
    bathrooms: int
    stories: int
    mainroad: str
    guestroom: str
    basement: str
    hotwaterheating: str
    airconditioning: str
    parking: int
    prefarea: str
    furnishingstatus: str


@app.post("/predict")
def predict_price(data: HousingInput):
    df = pd.DataFrame([data.dict()])

    prediction = model.predict(df)[0]

    return {"predicted_price": float(prediction)}
