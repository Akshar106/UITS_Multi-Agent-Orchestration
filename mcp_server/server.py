from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import requests
from duckduckgo_search import DDGS
import os
from dotenv import load_dotenv

app = FastAPI(title="MCP Server")

class MCPRequest(BaseModel):
    tool: str
    input: dict

class MCPResponse(BaseModel):
    output: dict

load_dotenv()

SERPAPI_KEY = os.getenv("SERPAPI_KEY")

def google_search(query: str, max_results: int = 5):
    if not SERPAPI_KEY:
        raise HTTPException(
            status_code=500,
            detail="SERPAPI_KEY not set"
        )

    url = "https://serpapi.com/search"

    params = {
        "engine": "google",
        "q": query,
        "api_key": SERPAPI_KEY,
        "num": max_results
    }

    response = requests.get(url, params=params, timeout=10)

    if response.status_code != 200:
        raise HTTPException(
            status_code=500,
            detail=f"SerpAPI error: {response.text}"
        )

    data = response.json()

    results = []
    for item in data.get("organic_results", []):
        results.append({
            "title": item.get("title"),
            "url": item.get("link"),
            "snippet": item.get("snippet")
        })

    return {
        "query": query,
        "results": results
    }



def github_repo_search(query: str, max_results: int = 5):
    url = "https://api.github.com/search/repositories"
    params = {
        "q": query,
        "per_page": max_results
    }

    headers = {
        "Accept": "application/vnd.github+json"
    }

    response = requests.get(url, params=params, headers=headers, timeout=10)

    if response.status_code != 200:
        raise HTTPException(status_code=500, detail="GitHub API error")

    data = response.json()

    repos = []
    for item in data.get("items", []):
        repos.append({
            "name": item["full_name"],
            "url": item["html_url"],
            "stars": item["stargazers_count"],
            "description": item["description"]
        })

    return {
        "query": query,
        "repositories": repos
    }


@app.post("/mcp", response_model=MCPResponse)
def handle_mcp(request: MCPRequest):
    tool = request.tool
    input_data = request.input

    if tool == "google_search":
        query = input_data.get("query")
        if not query:
            raise HTTPException(status_code=400, detail="Missing query")

        return MCPResponse(
            output=google_search(query)
        )

    elif tool == "github_search":
        query = input_data.get("query")
        if not query:
            raise HTTPException(status_code=400, detail="Missing query")

        return MCPResponse(
            output=github_repo_search(query)
        )

    else:
        raise HTTPException(status_code=400, detail=f"Unknown tool: {tool}")



# uvicorn server:app --host 0.0.0.0 --port 3333

# (venv) akshar1107@Mac mcp_server % 
# curl -X POST http://localhost:3333/mcp \
#   -H "Content-Type: application/json" \
#   -d '{
#     "tool": "github_search",
#     "input": {
#       "query": "faiss vector search"
#     }
#   }'

# (venv) akshar1107@Mac mcp_server % 
# curl -X POST http://localhost:3333/mcp \
#   -H "Content-Type: application/json" \
#   -d '{
#     "tool": "google_search",
#     "input": {
#       "query": "what are AI agents?"
#     }
#   }'