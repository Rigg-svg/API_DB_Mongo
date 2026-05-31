from bson import ObjectId
from pydantic import BaseModel, ConfigDict, Field, field_validator

class NotificationResponseModel(BaseModel):

    user_id_to: str = Field(..., alias="userIdTo") #to whom the notification is sent

    user_id_from: str = Field(..., alias="userIdFrom") #from whom the notification is sent 

    type: dict = Field(...) #required, e.g., {"type": "match", "id": "someId"}

    is_read: bool = Field(default=False, alias="isRead")

    created_at: str = Field(..., alias="createdAt")

    model_config = ConfigDict(
        populate_by_name=True,
        arbitrary_types_allowed=True,
        json_encoders={
            ObjectId: str
        }
    )