from pydantic import BaseModel, Field, ConfigDict


class ChatRequest(BaseModel):
    model_config = ConfigDict()

    message: str = Field(description="Input message comming from the user")
    thinking_mode: bool = Field(
        description="Enable thinking mode on the response", default=False
    )


class ChatResponse(BaseModel):
    model_config = ConfigDict()

    response: str = Field(description="Output mmessage comming from the LLM model")
    success: bool = Field(description="Check for the LLM response result", default=True)
