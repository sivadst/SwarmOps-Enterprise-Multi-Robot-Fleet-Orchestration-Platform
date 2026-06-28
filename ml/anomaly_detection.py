from sklearn.ensemble import IsolationForest
import numpy as np
import pickle
import os

def get_anomaly_model(weight_path="ml/weights/isolation_forest.pkl"):
    if os.path.exists(weight_path):
        with open(weight_path, "rb") as f:
            model = pickle.load(f)
    else:
        print("Training dummy Isolation Forest (Demonstration Mode)...")
        os.makedirs(os.path.dirname(weight_path), exist_ok=True)
        model = IsolationForest(n_estimators=100, contamination=0.01, random_state=42)
        
        # Dummy telemetry data: speed, vibration, motor_temp, sensor_noise
        X_train = np.random.randn(1000, 4)
        model.fit(X_train)
        
        with open(weight_path, "wb") as f:
            pickle.dump(model, f)
            
    return model

if __name__ == "__main__":
    model = get_anomaly_model()
    dummy_data = np.array([[1.0, 0.5, 30.0, 0.1], [0.0, 10.0, 100.0, 5.0]])
    predictions = model.predict(dummy_data)
    print("Anomaly predictions (1=normal, -1=anomaly):", predictions)
