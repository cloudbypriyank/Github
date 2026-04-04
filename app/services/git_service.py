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

    def create_repository(self, name: str, description: str = "", private: bool = False):
        url = f"{self.base_url}/user/repos"
        payload = {"name": name, "description": description, "private": private, "auto_init": True}
        response = requests.post(url, headers=self.headers, json=payload)
        
        if response.status_code != 201:
            raise HTTPException(
                status_code=response.status_code,
                detail=f"GitHub API error creating repo: {response.text}"
            )
        return response.json()

    def create_or_update_file(self, username: str, repo: str, path: str, message: str, content: str, sha: str = None):
        import base64
        url = f"{self.base_url}/repos/{username}/{repo}/contents/{path}"
        
        content_b64 = base64.b64encode(content.encode()).decode()
        payload = {
            "message": message,
            "content": content_b64
        }
        if sha:
            payload["sha"] = sha

        response = requests.put(url, headers=self.headers, json=payload)
        if response.status_code not in (200, 201):
            raise HTTPException(
                status_code=response.status_code,
                detail=f"GitHub API error committing file: {response.text}"
            )
        return response.json()