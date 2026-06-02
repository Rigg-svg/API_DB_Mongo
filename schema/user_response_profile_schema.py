from datetime import datetime
from typing import Optional
from schema.location_schema import LocationSchema

from pydantic import (BaseModel, ConfigDict, Field)

class ProfileResponseSchema(BaseModel):

    id: Optional[str] = Field(
        default=None,
        alias="_id"
    )

    credential_id: str = Field(
        alias="credentialId"
    )

    first_name: str = Field(
        alias="firstName"
    )

    last_name: str = Field(
        alias="lastName"
    )

    age: int = Field(..., ge=18, le=100)

    bio: Optional[str] = Field(default=None)

    profile_photos: list[str] = Field(
        alias="profilePhotos"
    )

    gender: str

    location: LocationSchema

    interests: list[str]

    #is_online: bool = Field(alias="isOnline")

    last_seen_at: Optional[datetime] = Field(
        default=None,
        alias="lastSeenAt"
    )

    created_at: datetime = Field(
        alias="createdAt"
    )

    updated_at: datetime = Field(
        alias="updatedAt"
    )

    model_config = ConfigDict(
        populate_by_name=True
    )