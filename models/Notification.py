from datetime import date, datetime, timezone
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field

class NotificationType(BaseModel):
    type: str = Field(..., description="Type of notification, e.g., 'match', 'message'")
    id : str = Field(..., description="ID of the related match or message")
    

class NotificationModel(BaseModel):

    id: Optional[str] = Field(default=None, alias="_id")

    user_id_to: str = Field(..., alias="userIdTo") #to whom the notification is sent

    user_id_from: str = Field(..., alias="userIdFrom") #from whom the notification is sent 

    type: NotificationType = Field(...) #required, e.g., "match" or "message"

    is_read: bool = Field(default=False, alias="isRead")

    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc), alias="createdAt")
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc), alias="updatedAt")

    model_config = ConfigDict(
        populate_by_name=True
    )