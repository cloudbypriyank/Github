from fastapi import APIRouter
from app.services.git_service import GitService
from app.schemas.git import IssueCreate, PullRequestCreate, AIWorkflowRequest, AIWorkflowResponse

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

@router.post("/ai-workflow", response_model=AIWorkflowResponse)
def execute_ai_workflow(req: AIWorkflowRequest):
    service = GitService()
    
    # 1. AI gives code
    initial_code = f"# Initial Code for {req.task_description}\ndef main():\n    print('Hello')\n\nif __name__ == '__main__':\n    main()"
    
    # 2. Create new repo
    repo_res = service.create_repository(req.repo_name, description="AI Generated Repo")
    
    # 3. Push initial code
    file_path = "main.py"
    push_res = service.create_or_update_file(
        username=req.username,
        repo=req.repo_name,
        path=file_path,
        message="Initial AI commit",
        content=initial_code
    )
    initial_sha = push_res["commit"]["sha"]
    file_sha = push_res["content"]["sha"]
    
    # 4. AI debugs and updates code
    debugged_code = initial_code.replace("print('Hello')", "print('Hello, World!')")
    commit_message = "AI Debug: Update greeting message"
    
    # 5. Commit after AI's debug response
    debug_push_res = service.create_or_update_file(
        username=req.username,
        repo=req.repo_name,
        path=file_path,
        message=commit_message,
        content=debugged_code,
        sha=file_sha
    )
    debug_sha = debug_push_res["commit"]["sha"]
    
    return AIWorkflowResponse(
        repo_url=repo_res["html_url"],
        initial_commit_sha=initial_sha,
        debug_commit_sha=debug_sha,
        commit_message=commit_message
    )