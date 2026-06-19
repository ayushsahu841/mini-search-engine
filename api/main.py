from fastapi import FastAPI
from fastapi.requests import Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import os

from api.trie_api import trie
from ranking.search_engine import search

app = FastAPI()

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

templates = Jinja2Templates(
    directory=os.path.join(BASE_DIR, "templates")
)

app.mount(
    "/static",
    StaticFiles(directory=os.path.join(BASE_DIR, "static")),
    name="static"
)

# Render homepage
@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )

# Search endpoint
@app.get("/search")
def search_query(q: str):
    results = search(q)

    return {
        "query": q,
        "results": [
            {
                "score": result["score"],
                "url": result["url"],
                "snippet": result["snippet"]
            }
            for result in results
        ]
    }

# Autocomplete endpoint
@app.get("/autocomplete")
def autocomplete(prefix: str):
    return trie.search_prefix(prefix)[:10]