import requests
import json

base_url = "http://localhost:8000/analytics"

res = requests.post(f"{base_url}/predict_anomaly", params={"speed": 1.5, "vibration": 0.2, "temp": 35.0, "noise": 0.05})
print("Anomaly:", res.json())

res = requests.post(f"{base_url}/predict_battery")
print("Battery:", res.json())

mission = {
    "id": "M-2024",
    "status": "COMPLETED",
    "distance": 120.5,
    "battery_consumed": 5.2
}
res = requests.post(f"{base_url}/mission_report", json=mission)
print("Report:", res.json())
