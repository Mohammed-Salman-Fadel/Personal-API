from fastapi import FastAPI
import json
from app.main import api

with open('connectors/profile.json', 'r') as prof:
    profile = json.loads(prof.read())


# HTTP METHODS
# ? GET
@api.get('/')
def main():
    return "Hello World"


@api.get('/profile')
def index():
    return {"name": profile}

@api.get('/profile/summary')
def profile_summary():
    return {"name": profile["name"], }


@api.get('/location')
def get_location():
    return profile["location"]


@api.get('/contact')
def get_contact():
    return profile["contact"]


@api.get('/links')
def get_links():
    return profile["links"]


@api.get('/education')
def get_education():
    return profile["education"]

@api.get('/experience')
def get_experience():
    return profile["experience"]


@api.get('/skills')
def get_skills():
    return profile["skills"]


@api.get('/languages')
def get_languages():
    return profile["languages"]
