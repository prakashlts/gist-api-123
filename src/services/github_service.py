import httpx
from typing import List
from src.models.gist import Gist, GistFile


class GitHubService:
    BASE_URL = "https://api.github.com"

    def __init__(self):
        self.client = httpx.AsyncClient(timeout=10.0)

    async def get_user_gists(self, username: str, page: int = 1, per_page: int = 30) -> List[Gist]:
        """Fetch public gists for a given Github user."""
        url = f"{self.BASE_URL}/users/{username}/gists"
        params = {"page": page, "per_page": min(per_page, 100)}

        try:
            response = await self.client.get(url, params=params)
        except httpx.RequestError as e:
            raise ValueError(f"Failed to connect to GitHub API: {str(e)}")

        if response.status_code == 404:
            raise ValueError(f"User '{username}' not found")
        elif response.status_code != 200:
            raise ValueError(f"Github API error: {response.status_code}")
        
        gists_data = response.json()
        return [self._parse_gist(gist) for gist in gists_data]
    

    def _parse_gist(self, data: dict) -> Gist:
        """Parse Github API response to Gist model"""
        files = [
            GistFile(
                filename=filename,
                type=file_data.get("type", ""),
                language=file_data.get('language'),
                size=file_data.get("size", 0)
        )
        for filename, file_data in data.get("files", {}).items()
        ]

        return Gist(
            id=data["id"],
            description=data.get("description"),
            public=data.get("public", True),
            html_url=data["html_url"],
            files=files,
            created_at=data["created_at"],
            updated_at=data["updated_at"]
        )
    

github_service = GitHubService()
