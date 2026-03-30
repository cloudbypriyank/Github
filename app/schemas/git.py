from pydantic import BaseModel

class IssueCreate(BaseModel):
    title: str
    body: str

class PullRequestCreate(BaseModel):
    title: str
    body: str
    head: str
    base: str
