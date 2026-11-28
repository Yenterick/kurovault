from functools import lru_cache
from langchain_nvidia_ai_endpoints import ChatNVIDIA, NVIDIAEmbeddings
from langchain_core.messages import BaseMessage


@lru_cache(maxsize=1)
def get_chat_model() -> ChatNVIDIA:
    return ChatNVIDIA(model="nvidia/nemotron-3-ultra-550b-a55b")


@lru_cache(maxsize=1)
def get_embedding_model() -> NVIDIAEmbeddings:
    return NVIDIAEmbeddings(model="nvidia/nemotron-3-ultra-550b-a55b", truncate="END")


def extract_text_from_message(message: BaseMessage) -> str:
    if hasattr(message, "content_blocks"):
        return "".join(
            block.get("text", "")
            for block in message.content_blocks
            if isinstance(block, dict) and block.get("type") == "text"
        )

    content = message.content
    if isinstance(content, str):
        return content

    if isinstance(content, list):
        parts: list[str] = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict) and block.get("type") == "text":
                parts.append(block.get("text", ""))
        return "".join(parts)

    return ""
