from functools import lru_cache
from langchain_nvidia_ai_endpoints import ChatNVIDIA


@lru_cache(maxsize=1)
def get_chat_model() -> ChatNVIDIA:
    return ChatNVIDIA(model="nvidia/nemotron-3-ultra-550b-a55b")
