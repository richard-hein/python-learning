# from app.core.config import APP_NAME, DEBUG, MODEL_NAME

# def main():
#     print(f"Application: {APP_NAME}")
#     print(f"Debug mode: {DEBUG}")
#     print(f"Model: {MODEL_NAME}")
    
    
# if __name__== "__main__":
#     main()

from fastapi import FastAPI
from app.schemas import StudentCreate

app = FastAPI()


@app.post("/students")
def create_student(student: StudentCreate):
    return {
        "message": "Student created successfully",
        "student": student
    }