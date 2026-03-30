import requests
import os
from fastapi import HTTPException

class GitService:
    def __init__(self):
        self.base_url = "https://api.github.com"
        token = os.getenv("GITHUB_TOKEN")
        
        self.headers = {
            "Authorization": f"token {token}",
            "Accept": "application/vnd.github.v3+json",
            "User-Agent": "FastAPI-Git-App"
        }
    
    def get_user(self, username: str):
        url = f"{self.base_url}/users/{username}"
        response = requests.get(url, headers=self.headers)
        if response.status_code != 200:
            raise HTTPException(
                status_code=response.status_code,
                detail=f"GitHub API error: {response.text}"
            )
        return response.json()

    def create_issue(self, username: str, repo: str, title: str, body: str):
        url = f"{self.base_url}/repos/{username}/{repo}/issues"
        payload = {"title": title, "body": body}
        response = requests.post(url, headers=self.headers, json=payload)
        
        if response.status_code != 201:
            if response.status_code == 404:
                raise HTTPException(
                    status_code=404,
                    detail=f"Repository '{username}/{repo}' not found. Please check repo name or token permissions."
                )
            raise HTTPException(
                status_code=response.status_code,
                detail=f"GitHub API error: {response.text}"
            )
        return response.json()

    def create_pull_request(self, username: str, repo: str, title: str, body: str, head: str, base: str):
        url = f"{self.base_url}/repos/{username}/{repo}/pulls"
        payload = {"title": title, "body": body, "head": head, "base": base}
        response = requests.post(url, headers=self.headers, json=payload)
        
        if response.status_code != 201:
            if response.status_code == 404:
                raise HTTPException(
                    status_code=404,
                    detail=f"Repository '{username}/{repo}' not found. Please check repo name or token permissions."
                )
            raise HTTPException(
                status_code=response.status_code,
                detail=f"GitHub API error: {response.text}"
            )
        return response.json()