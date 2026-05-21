from fastapi import FastAPI
from pydantic import BaseModel, ConfigDict
import joblib

app = FastAPI()

model = joblib.load("model.pkl")

class_names = [
    "setosa",
    "versicolor",
    "virginica"
]

@app.get("/")
def home():
    return {"message": "Servidor funcionando"}




class IrisInput(BaseModel):

    model_config = ConfigDict(extra="forbid")

    sepal_length: float
    sepal_width: float
    petal_length: float
    petal_width: float



@app.post("/predict")
def predict(data: IrisInput):

    features = [[
        data.sepal_length,
        data.sepal_width,
        data.petal_length,
        data.petal_width
    ]]

    prediction = model.predict(features)

    return {
        "prediction": class_names[int(prediction[0])]
    }