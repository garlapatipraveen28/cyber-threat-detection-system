import pandas as pd

def load_data(path):
    df = pd.read_csv(path)
    return df

def preprocess(df):
    df = df.copy()
    
    # Feature engineering
    df["failure_ratio"] = df["failed_logins"] / (df["login_attempts"] + 1)
    
    X = df[["failed_logins", "login_attempts", "data_transfer_mb", "failure_ratio"]]
    y = df["is_suspicious"]
    
    return X, y