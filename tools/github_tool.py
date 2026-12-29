import requests
import os
from dotenv import load_dotenv

load_dotenv()

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")

def search_repositories(query="python", limit=3):
    headers = {"Accept": "application/vnd.github+json"}
    # Public search works without a token, but an empty one is rejected
    if GITHUB_TOKEN:
        headers["Authorization"] = f"token {GITHUB_TOKEN}"

    response = requests.get(
        "https://api.github.com/search/repositories",
        params={"q": query, "sort": "stars", "order": "desc"},
        headers=headers,
        timeout=10,
    )
    response.raise_for_status()

    repos = response.json()["items"][:limit]

    return [
        {
            "name": repo["full_name"],
            "stars": repo["stargazers_count"],
            "url": repo["html_url"],
            "description": repo["description"]
        }
        for repo in repos
    ]
