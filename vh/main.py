from fastapi import FastAPI,Depends
from sqlalchemy.orm import Session
import student_service
from database import Base,engine,get_db
from schemas import StudentCreate, StudentUpdate, ApiResponse

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def home():
    return {
        "API đang chạy"
    }

@app.get("/students",response_model=ApiResponse)
def get_student(db: Session = Depends(get_db)):
    return student_service.get_students(db)

@app.get("/students/{student_id}",response_model=ApiResponse)
def get_student_id(student_id: int, db: Session = Depends(get_db)):
    return student_service.get_student_by_id(student_id,db)

@app.post("/students",response_model=ApiResponse)
def new_student(item: StudentCreate, db: Session = Depends(get_db)):
    return student_service.add_student(item,db)

@app.put("/students/{student_id}",response_model=ApiResponse)
def student_update(student_id: int, item: StudentUpdate, db: Session = Depends(get_db)):
    return student_service.update_student(student_id,item,db)

@app.delete("/students/{student_id}",response_model=ApiResponse)
def student_delete(student_id: int, db: Session = Depends(get_db)):
    return student_service.delete_student(student_id,db)

@app.get("/students/search/{keyword}",response_model=ApiResponse)
def student_search(keyword: str, db: Session = Depends(get_db)):
    return student_service.search_student(keyword,db)