from fastapi import FastAPI
from pydantic import BaseModel
import pickle
import pandas as pd

from database import save_prediction
from explain import get_shap_explanation

app = FastAPI(title="Gen Z Mental Health Prediction API")

model = pickle.load(open("best_model(2).pkl", "rb"))
scaler = pickle.load(open("scaler(2).pkl", "rb"))

feature_names = [
    "Age",
    "Gender",
    "Daily_Screen_Time_Hours",
    "Social_Media_Hours",
    "Sleep_Hours",
    "Stress_Level",
    "Productivity_Score",
    "Academic_Performance",
    "Anxiety_Level",
    "Exercise_Hours_Per_Week",
    "Night_Usage",
    "Cyberbullying_Experience",
    "Relationship_Status"
]

risk_map = {
    0: "High Risk",
    1: "Low Risk"
}

class UserInput(BaseModel):
    Age: int
    Gender: int
    Daily_Screen_Time_Hours: float
    Social_Media_Hours: float
    Sleep_Hours: float
    Stress_Level: int
    Productivity_Score: int
    Academic_Performance: int
    Anxiety_Level: int
    Exercise_Hours_Per_Week: float
    Night_Usage: int
    Cyberbullying_Experience: int
    Relationship_Status: int

@app.get("/")
def home():
    return {
        "message": "Gen Z Mental Health Prediction API is running"
    }

@app.post("/predict")
def predict(data: UserInput):

    input_df = pd.DataFrame([data.dict()])
    input_df = input_df[feature_names]

    input_scaled = scaler.transform(input_df)

    prediction = model.predict(input_scaled)[0]
    prediction_label = risk_map.get(int(prediction), str(prediction))

    explanation = get_shap_explanation(
        model=model,
        input_scaled=input_scaled,
        feature_names=feature_names
    )

    save_prediction(data.dict(), prediction_label)

    return {
        "prediction": prediction_label,
        "explanation": explanation,
        "message": "Prediction saved successfully"
    }