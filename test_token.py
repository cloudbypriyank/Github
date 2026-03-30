import requests
import os
from dotenv import load_dotenv

load_dotenv()

token = os.getenv("GITHUB_TOKEN")
headers = {
    "Authorization": f"token {token}",
    "Accept": "application/vnd.github.v3+json",
}

response = requests.get("https://api.github.com/user", headers=headers)
print(f"Status: {response.status_code}")
if response.status_code == 200:
    print(f"Authenticated as: {response.json().get('login')}")
else:
    print(f"Error: {response.text}")
