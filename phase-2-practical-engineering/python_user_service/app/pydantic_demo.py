from pydantic import BaseModel, Field, EmailStr


class Student(BaseModel):
    name: str = Field(min_length=2)
    age: int = Field(ge=0, le=120)
    email: EmailStr
    enrolled: bool
    

student = Student(
    name="Richard",
    age="26",
    email="richard@gmail.com",
    enrolled=True
)

print(student)
print(type(student.age))