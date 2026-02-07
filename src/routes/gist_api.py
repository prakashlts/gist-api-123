from fastapi import APIRouter, HTTPException, Query
from src.models.gist import GistListResponse
from src.services.github_service import github_service

router = APIRouter()

@router.get("/{username}", response_model=GistListResponse)
async def get_user_gists(username: str, 
                         page: int = Query(1, ge=1, description="Page number"), 
                         per_page: int = Query(30, ge=1, le=100, description="Items per page")):
    """
    Get public gists for a Github user.

    - **username**: Github username
    - **page**: Page number 
    - **per_page**: Items per page
    """
    try:
        gists = await github_service.get_user_gists(username=username, page=page, per_page=per_page)
        return GistListResponse(
            username=username,
            gists=gists,
            total_count=len(gists)
        )

    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

