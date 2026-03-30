import requests
import os
from dotenv import load_dotenv

load_dotenv()

token = os.getenv("GITHUB_TOKEN")
headers = {
    "Authorization": f"token {token}",
    "Accept": "application/vnd.github.v3+json",
}

repo = "SPM"
username = "cloudbypriyank"

response = requests.get(f"https://api.github.com/repos/{username}/{repo}/branches", headers=headers)
print(f"Status: {response.status_code}")
if response.status_code == 200:
    branches = response.json()
    for b in branches:
        print(f"Branch: {b['name']}")
else:
    print(f"Error: {response.text}")
