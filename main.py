from fastapi import FastAPI, Query

app = FastAPI()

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