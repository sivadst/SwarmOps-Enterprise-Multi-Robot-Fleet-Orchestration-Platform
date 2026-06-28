import requests
res = requests.get("http://localhost:8000/fleet/state")
print("Fleet State:", res.status_code, res.json())
