from pydantic import BaseModel
from typing import Union, Optional

class GithubReadMe(BaseModel):
    name: str
    path: str
    url: str


class GithubRepoContent(BaseModel):
    content: str
    name: str
    path: str
    url: str

class GitHubProfileResponse(BaseModel):
    login: str
    name: str | None = None
    public_repos: int

class GitHubRepositoryResponse(BaseModel):
    name: str
    description: str | None = None
    stargazers_count: int