from pydantic import BaseModel, Field, EmailStr


class StudentCreate(BaseModel):
    name: str = Field(min_length=2)
    age: int = Field(ge=0, le=120)
    email: EmailStr
    enrolled: bool