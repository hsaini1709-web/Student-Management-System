
from pydantic import BaseModel, Field, ConfigDict


class ActivityCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    student_id: int = Field(gt=0)
    activity_name: str = Field(min_length=1, max_length=100)
    description: str = Field(min_length=1, max_length=500)


class ActivityUpdate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    activity_name: str = Field(min_length=1, max_length=100)
    description: str = Field(min_length=1, max_length=500)
