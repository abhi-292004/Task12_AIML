from fastapi import FastAPI
import joblib
import pandas as pd

app = FastAPI()

model = joblib.load("models/calibrated_model.pkl")
scaler = joblib.load("models/scaler.pkl")

@app.get("/")
def home():
    return {
        "message": "Binary Classification API Running"
    }

@app.post("/predict")
def predict(
        Pclass:int,
        Sex:int,
        Age:float,
        Fare:float,
        SibSp:int,
        Parch:int,
        Embarked:int
    ):

    data = pd.DataFrame(
        [[
            Pclass,
            Sex,
            Age,
            Fare,
            SibSp,
            Parch,
            Embarked
        ]],
        columns=[
            'Pclass',
            'Sex',
            'Age',
            'Fare',
            'SibSp',
            'Parch',
            'Embarked'
        ]
    )

    data = scaler.transform(data)

    pred = model.predict(data)
    prob = model.predict_proba(data)

    return {
        "prediction": int(pred[0]),
        "probability": float(prob[0][1])
    }