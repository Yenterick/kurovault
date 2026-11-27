from fastapi import APIRouter, status
from fastapi.responses import JSONResponse

router = APIRouter()


@router.get("/", description="Endpoint to check the server status.")
async def health_check():
    return JSONResponse(
        status_code=status.HTTP_200_OK,
        content={"message": "KuroVault API is up and running!"},
    )
