from app.core.llm_configuration import get_chat_model


class ChatService:
    def __init__(self) -> None:
        llm = get_chat_model()
