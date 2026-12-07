from fastapi import FastAPI
from connectors.github import github_router

api = FastAPI()
api.include_router(github_router)