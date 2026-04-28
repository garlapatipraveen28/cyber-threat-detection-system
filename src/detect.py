import pickle
import pandas as pd

def load_model():
    with open("../models/model.pkl", "rb") as f:
        return pickle.load(f)

def predict_threat(input_data):
    model = load_model()
    
    df = pd.DataFrame([input_data])
    df["failure_ratio"] = df["failed_logins"] / (df["login_attempts"] + 1)
    
    prediction = model.predict(df)[0]
    
    return "THREAT DETECTED" if prediction == 1 else "SAFE"