from bson import ObjectId
from pydantic import BaseModel, ConfigDict, Field
from typing import Optional

class MatchStatusUpdate(BaseModel):
    status: str = Field(..., description="New status for the match, e.g., 'accepted' or 'rejected'")

class MatchModel(BaseModel):

    id: Optional[str] = Field(default=None, alias="_id")

    matchedBy: str = Field(...) #required #userId of the one who initiated the match

    matchedWith: str = Field(...) #required #userId of the one who is being matched

    status : str = "pending" #pending, accepted, rejected

    model_config = ConfigDict(
        populate_by_name=True,
        arbitrary_types_allowed=True,
        json_encoders={
            ObjectId: str
        })