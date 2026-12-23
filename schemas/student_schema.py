
import re
from pydantic import BaseModel, Field, ConfigDict, field_validator


class StudentCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    full_name: str = Field(min_length=1, max_length=100)
    age: int = Field(gt=0)
    email: str = Field(min_length=1, max_length=255)

    @field_validator("email")
    @classmethod
    def validate_email(cls, value):
        value = value.lower()

        if not re.fullmatch(
            r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+",
            value
        ):
            raise ValueError("Invalid email address")

        return value


class StudentUpdate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    full_name: str = Field(min_length=1, max_length=100)
    age: int = Field(gt=0)
    email: str = Field(min_length=1, max_length=255)

    @field_validator("email")
    @classmethod
    def validate_email(cls, value):
        value = value.lower()

        if not re.fullmatch(
            r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+",
            value
        ):
            raise ValueError("Invalid email address")

        return value
