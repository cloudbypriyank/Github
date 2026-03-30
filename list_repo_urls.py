import requests
import os
from dotenv import load_dotenv

load_dotenv()

token = os.getenv("GITHUB_TOKEN")
headers = {
    "Authorization": f"token {token}",
    "Accept": "application/vnd.github.v3+json",
}

response = requests.get("https://api.github.com/user/repos", headers=headers)
if response.status_code == 200:
    repos = response.json()
    for r in repos:
        print(f"Repo: {r['name']}, URL: {r['clone_url']}")
else:
    print(f"Error: {response.status_code}")
