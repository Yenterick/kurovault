from fastapi import APIRouter, Depends, status
from fastapi.responses import JSONResponse

from app.api.v1.deps import get_chat_service
from app.domain.dto.chat_dto import ChatRequest
from app.services.chat_service import ChatService

router = APIRouter()


@router.post("/")
async def chat(request: ChatRequest, service: ChatService = Depends(get_chat_service)):
    response = service.execute(ChatRequest(message=request.message))

    return JSONResponse(
        status_code=status.HTTP_200_OK
        if response.success
        else status.HTTP_500_INTERNAL_SERVER_ERROR,
        content=dict(response),
    )
