import os
import requests
from dotenv import load_dotenv

load_dotenv()

url = "https://api.adzuna.com/v1/api/jobs/in/search/1"
params = {
    "app_id": os.getenv("ADZUNA_APP_ID"),
    "app_key": os.getenv("ADZUNA_APP_KEY"),
    "what": "data engineer",
    "results_per_page": 50,
}

response = requests.get(url, params=params, timeout=30)
response.raise_for_status()
data = response.json()

print("Total jobs:", data["count"])
print(data["results"][0])