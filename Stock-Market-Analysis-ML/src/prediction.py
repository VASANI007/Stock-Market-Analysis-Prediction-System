import joblib
import os

def load_model():
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    path = os.path.join(BASE_DIR, "models", "stock_model.pkl")
    
    return joblib.load(path)

def predict(model, X):
    return model.predict(X)