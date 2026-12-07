from fastapi import FastAPI
from fastapi import APIRouter
from app.main import api 
import schemas.github

owner = "Mohammed Salman Fadel"
repos = ["", ""]

github_router = APIRouter(prefix="/github", tags=["GitHub"])


@api.get('/repos/{owner}/{repos[0]}')


@api.get('/repos/{owner}/{repo}/languages')

@api.get('/repos/{owner}/{repo}/readme', response_model=github.readme)
def get_readme():
    



@api.get('/repos/{owner}/{repo}/releases/latest')
def get_latest_releases():
    return 0


@api.get('/repos/{owner}/{repo}/readme')
def get_repo_readme():
    