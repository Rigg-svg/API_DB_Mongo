from pydantic import (BaseModel, ConfigDict, EmailStr, Field, field_validator)

class UserRegisterSchema(BaseModel):

    email: EmailStr

    password: str = Field(
        min_length=8,
        max_length=128
    )

    @field_validator("password")
    @classmethod
    def validate_password(cls, value):

        if " " in value:
            raise ValueError(
                "Password cannot contain spaces"
            )

        return value

    model_config = ConfigDict(
        str_strip_whitespace=True
    )