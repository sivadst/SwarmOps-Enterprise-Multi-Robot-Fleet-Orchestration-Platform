from fastapi import APIRouter
from ml.anomaly_detection import get_anomaly_model
from ml.battery_lstm import get_battery_model
from ml.congestion_gnn import get_gnn_model
from ml.scheduler_dqn import get_dqn_model
from ml.llm_summary import generate_mission_report
import numpy as np
import torch

router = APIRouter(prefix="/analytics", tags=["analytics"])

# Load models once (Demonstration mode: creates dummy weights if missing)
anomaly_model = get_anomaly_model()
battery_model = get_battery_model()
congestion_model = get_gnn_model()
scheduler_model = get_dqn_model()

@router.post("/predict_anomaly")
async def predict_anomaly(speed: float, vibration: float, temp: float, noise: float):
    # -1 is anomaly, 1 is normal
    features = np.array([[speed, vibration, temp, noise]])
    pred = anomaly_model.predict(features)[0]
    return {"is_anomaly": bool(pred == -1)}

@router.post("/predict_battery")
async def predict_battery():
    # Dummy input representing sequence of past states
    dummy_input = torch.rand(1, 10, 3)
    time_left = battery_model(dummy_input).item()
    return {"estimated_time_remaining": time_left}

@router.post("/mission_report")
async def get_mission_report(mission: dict):
    report = generate_mission_report(mission)
    return {"report": report}
