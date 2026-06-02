from datetime import date, datetime, timezone
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field

# =========================
# Location Model
class LocationModel(BaseModel):

    country: str = Field(...) #required
    city: str = Field(...) #required


# =========================
# Profile Model
class ProfileModel(BaseModel):

    id: Optional[str] = Field(default=None, alias="_id")

    credential_id: str = Field(alias="credentialId")

    first_name: str = Field(alias="firstName", max_length=50)

    last_name: str = Field(alias="lastName", max_length=50)

    age: int = Field(..., ge=18, le=100) #required, must be between 18 and 100

    bio: Optional[str] = Field(default=None, max_length=500)

    profile_photos: list[str] = Field(default_factory=list, max_length=5, alias="profilePhotos")

    birth_date: datetime = Field(..., alias="birthDate") #required

    gender: str = Field(...) #required

    location: LocationModel

    interests: list[str] = Field(..., min_length=1, max_length=10)

    matches: list[str] = Field(default_factory=list)

    #is_online: bool = Field(default=False, alias="isOnline")

    last_seen_at: Optional[datetime] = Field(default=None, alias="lastSeenAt")
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc), alias="createdAt")
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc), alias="updatedAt")

    model_config = ConfigDict(
        populate_by_name=True
    )
    