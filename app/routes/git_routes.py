from fastapi import APIRouter
from app.services.git_service import GitService
from app.schemas.git import IssueCreate, PullRequestCreate

router = APIRouter()

@router.get("/user/{username}")
def get_user(username: str):
    return GitService().get_user(username)

@router.post("/user/{username}/repo/{repo}/issue")
def create_issue(username: str, repo: str, issue: IssueCreate):
    return GitService().create_issue(username, repo, issue.title, issue.body)

@router.post("/user/{username}/repo/{repo}/pull")
def create_pull_request(username: str, repo: str, pull: PullRequestCreate):
    return GitService().create_pull_request(username, repo, pull.title, pull.body, pull.head, pull.base)