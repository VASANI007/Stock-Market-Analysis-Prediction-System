import joblib
from sklearn.ensemble import RandomForestRegressor

def train_model(X, y, path):
    model = RandomForestRegressor(n_estimators=100)
    model.fit(X, y)
    
    joblib.dump(model, path)
    
    return model