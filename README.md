# FastAPI GitHub Integration

A production-ready FastAPI application that integrates with the GitHub API to manage users, issues, and pull requests.

## ✨ Features
- **AI GitHub Workflow**: Automatically scaffold repos, generate code, debug, and commit via an AI-orchestrated pipeline.
- **User Discovery**: Fetch GitHub profile details.
- **Issue Management**: Create new issues in repositories.
- **Pull Request Creation**: Automate PR generation between branches.
- **Error Handling**: Graceful error handling for GitHub API responses (404, 403, 422).
- **Security**: Environment-based configuration for tokens.

## 🛠️ Tech Stack
- **FastAPI**: Modern, high-performance web framework.
- **Pydantic**: Data validation and schema definition.
- **Requests**: HTTP client for GitHub API interaction.
- **Python-dotenv**: Environment variable management.

## 📁 Project Structure
- `app/`: Source code
  - `main.py`: Application entry point and configuration.
  - `routes/`: API endpoint definitions (GitHub routes).
  - `services/`: Business logic for GitHub API interaction.
  - `schemas/`: Pydantic models for request validation.
- `requirements.txt`: Python dependencies.
- `.env`: API configuration and sensitive tokens.

## 🚀 Getting Started

### 1. Prerequisites
- Python 3.9+
- A [GitHub Personal Access Token](https://github.com/settings/tokens) (with `repo` permissions).

### 2. Setup
Clone the repository and install dependencies:
```bash
pip install -r requirements.txt
```

### 3. Configuration
Create a `.env` file in the root directory:
```env
# GitHub Configuration
GITHUB_TOKEN=your_github_token_here
PROJECT_NAME="FastAPI GitHub Integration"
```

### 4. Running the App
Start the development server with Uvicorn:
```bash
uvicorn app.main:app --reload
```
Alternatively, run it as a standalone script:
```bash
python app/main.py
```
The API will be available at `http://127.0.0.1:8000`.

## 📖 API Documentation
Once the server is running, visit:
- **Swagger UI**: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- **ReDoc**: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

### Example Endpoints
- `GET /user/{username}`: Fetch user information.
- `POST /user/{username}/repo/{repo}/issue`: Create a new issue.
- `POST /user/{username}/repo/{repo}/pull`: Create a new pull request.
- `POST /ai-workflow`: End-to-end AI automation flow for dynamic repository generation and code pushing.
