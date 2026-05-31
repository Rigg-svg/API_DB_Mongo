from datetime import date, datetime, timezone
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field

class MessageModel(BaseModel):

    id: Optional[str] = Field(default=None, alias="_id")

    sender_id: str = Field(..., alias="senderId") #required

    receiver_id: str = Field(..., alias="receiverId") #required

    content: str = Field(...) #required

    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc), alias="createdAt")
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc), alias="updatedAt")

    model_config = ConfigDict(
        populate_by_name=True
    )