import requests
import json
import os

def generate_mission_report(mission_data: dict, ollama_url: str = "http://localhost:11434/api/generate", model_name: str = "phi3:mini") -> str:
    prompt = f"Summarize the following robotics mission data into a concise report: {json.dumps(mission_data)}"
    
    # Try Ollama first
    try:
        response = requests.post(ollama_url, json={
            "model": model_name,
            "prompt": prompt,
            "stream": False
        }, timeout=2.0)
        
        if response.status_code == 200:
            return response.json().get("response", "Error parsing Ollama response.")
    except (requests.exceptions.ConnectionError, requests.exceptions.Timeout):
        pass # Ollama unavailable. Falling back to local extractive fallback...
    
    # Fast Extractive Fallback
    return f"Mission Report: {mission_data.get('id')} ended with {mission_data.get('status')}. " \
           f"Distance: {mission_data.get('distance')}m, Battery: {mission_data.get('battery_consumed')}%."

if __name__ == "__main__":
    dummy_data = {
        "id": "M-1029",
        "status": "SUCCESS",
        "distance": 450.2,
        "battery_consumed": 12.5,
        "events": ["Obstacle avoided at rack 4", "Re-routed due to congestion"]
    }
    print(generate_mission_report(dummy_data))
