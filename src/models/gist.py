from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class GistFile(BaseModel):
    filename: str
    type: str
    language: Optional[str]
    size: int


class Gist(BaseModel):
    id: str
    description: Optional[str]
    public: bool
    html_url: str
    files: List[GistFile]
    created_at: datetime
    updated_at: datetime


class GistListResponse(BaseModel):
    username: str
    gists: List[Gist]
    total_count: int

    