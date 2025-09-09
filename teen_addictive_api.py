from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

# Load the trained model
model = joblib.load('D:\\Final Project KIT\\EDA\\Teen_Addictive_model.joblib')

app = FastAPI()

class UserInput(BaseModel):
    Daily_Usage_Hours: float
    Phone_Checks_Per_Day: int
    Apps_Used_Daily: int
    Time_on_Social_Media: float
    Time_on_Gaming: float
    Social_Interactions: int

@app.post("/predict")
def predict_addiction(user_input: UserInput):
    features = np.array([[
        user_input.Daily_Usage_Hours,
        user_input.Phone_Checks_Per_Day,
        user_input.Apps_Used_Daily,
        user_input.Time_on_Social_Media,
        user_input.Time_on_Gaming,
        user_input.Social_Interactions
    ]])
    prediction = model.predict(features)[0]
    probability = model.predict_proba(features)[0, 1]
    return {
        "addiction": int(prediction),
        "probability of addiction": float(probability)
    }
