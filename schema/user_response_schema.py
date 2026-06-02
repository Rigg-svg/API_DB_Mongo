from datetime import datetime
from typing import Optional
from schema.location_schema import LocationSchema

from pydantic import (BaseModel, ConfigDict, Field)

class ProfileResponseSchema(BaseModel):

    id: Optional[str] = Field(default=None, alias="_id")

    first_name: str = Field(alias="firstName")

    last_name: str = Field(alias="lastName")

    age: int = Field(..., ge=18, le=100) #required, must be between 18 and 100

    bio: Optional[str] = Field(default=None)

    profile_photos: list[str] = Field(default_factory=list, alias="profilePhotos")

    birth_date: datetime = Field(alias="birthDate")

    gender: str

    location: LocationSchema

    interests: list[str]

    matches: list[str] = Field(default_factory=list)

    #is_online: bool = Field(alias="isOnline")

    last_seen_at: Optional[datetime] = Field(default=None, alias="lastSeenAt")

    model_config = ConfigDict(
        populate_by_name=True
    )
