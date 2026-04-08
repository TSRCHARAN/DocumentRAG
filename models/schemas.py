from pydantic import BaseModel, field_validator

class Message(BaseModel):
    text: str

    @field_validator("text")
    def validate_length(cls, v):
        if len(v) > 500:
            raise ValueError("Max 500 chars allowed")
        return v