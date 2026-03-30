import requests
import os
from dotenv import load_dotenv

load_dotenv()

token = os.getenv("GITHUB_TOKEN")
headers = {
    "Authorization": f"token {token}",
    "Accept": "application/vnd.github.v3+json",
}

username = "cloudbypriyank"

response = requests.get(f"https://api.github.com/user/repos", headers=headers)
if response.status_code == 200:
    repos = response.json()
    for repo in repos:
        branches_res = requests.get(f"https://api.github.com/repos/{username}/{repo['name']}/branches", headers=headers)
        if branches_res.status_code == 200:
            branches = branches_res.json()
            if len(branches) > 1:
                print(f"Repo: {repo['name']}, Branches: {[b['name'] for b in branches]}")
else:
    print(f"Error: {response.text}")
