from app.core.llm_configuration import get_chat_model, extract_text_from_message
from app.domain.dto.chat_dto import ChatRequest, ChatResponse


class ChatService:
    def __init__(self) -> None:
        self.llm = get_chat_model()

    def execute(self, request: ChatRequest) -> ChatResponse:
        try:
            response_message = extract_text_from_message(
                self.llm.invoke(request.message, thinking_mode=request.thinking_mode)
            )

            return ChatResponse(response=response_message)
        except Exception as e:
            return ChatResponse(
                response=f"There was an error calling the LLM: {str(e)}",
                success=False,
            )
