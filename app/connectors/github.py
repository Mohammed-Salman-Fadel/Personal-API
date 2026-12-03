from fastapi import FastAPI
from ..app.main import api

owner = "Mohammed Salman Fadel"
repos = ["", ""]


@api.get('/repos/{owner}/{repos[0]}')
def 

@api.get('/repos/{owner}/{repo}/languages')

@api.get('/repos/{owner}/{repo}/readme')

@api.get('/repos/{owner}/{repo}/releases/latest')
def get_latest_releases():
    return 0