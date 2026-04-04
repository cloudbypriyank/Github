from pydantic import BaseModel

class IssueCreate(BaseModel):
    title: str
    body: str

class PullRequestCreate(BaseModel):
    title: str
    body: str
    head: str
    base: str

class AIWorkflowRequest(BaseModel):
    task_description: str
    repo_name: str
    username: str

class AIWorkflowResponse(BaseModel):
    repo_url: str
    initial_commit_sha: str
    debug_commit_sha: str
    commit_message: str
