from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware
from app.routes.git_routes import router

from dotenv import load_dotenv
import requests
import os

load_dotenv()

##Load git token here
TOKEN = os.getenv("GITHUB_TOKEN")


app = FastAPI(
)

app.include_router(router)

@app.get("/")
def root():
    return {"message": "Welcome to FastAPI Project"}