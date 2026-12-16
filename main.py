from fastapi import FastAPI, Query
from pydantic import BaseModel, Field
app = FastAPI()
class Student(BaseModel):
    name: str
    age: int = Field(gt=0, lt=100)
    marks: int = Field(ge=0, le=100)
@app.get("/")
def home():
    return {"message": "Welcome to EduAssist AI!"}
@app.get("/students/{student_id}")
def get_student(student_id: int):
    return {
        "student_id": student_id,
        "message": "Student details retrieved successfully"
    }
@app.get("/students")
def get_students(
    age_gt: int = Query(gt=0, lt=100),
    marks: int = Query(ge=0, le=100),
    name: str = Query(
        min_length=3,
        max_length=20,
        pattern="^[A-Za-z]+$"
    )
):
    return {
        "minimum_age": age_gt,
        "marks": marks,
        "name": name
    }
class StudentResponse(BaseModel):
    name: str
    age: int
    marks: int
@app.post("/students/register", response_model=StudentResponse)
def create_student(student: Student):
    return student
