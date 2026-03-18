import pandas as pd
import os

def load_data():
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    path = os.path.join(BASE_DIR, "data", "ml_ready_data.csv")
    
    df = pd.read_csv(path)
    df["Date"] = pd.to_datetime(df["Date"])
    
    return df