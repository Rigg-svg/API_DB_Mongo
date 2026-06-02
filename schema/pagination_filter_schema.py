from pydantic import BaseModel, Field

class ProfileFilterRequest(BaseModel):
    interests: list[str] = Field(..., min_length=1, max_length=10) #required, must have at least 1 interest and at most 10 interests
    skip: int = Field(default=0, ge=0)
    limit: int = Field(default=10, ge=1, le=100)

class PaginationFilterRequest(BaseModel):
    skip: int = Field(default=0, ge=0)
    limit: int = Field(default=10, ge=1, le=100)