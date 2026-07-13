from sqlalchemy.orm import Session
from models import StudentModel
from schemas import StudentCreate, StudentUpdate, StudentResponse
from fastapi import HTTPException,status

def success_response(message, data=None):
    return {
        "success": True,
        "message": message,
        "data": data
    }

def get_students(db: Session):
    students = db.query(StudentModel).all()

    data = [StudentResponse.model_validate(student) for student in students]

    return success_response (
        "Lấy danh sách sinh viên thành công",
        data
    )

def get_student_by_id(student_id: int, db: Session):
    student = db.query(StudentModel).filter(StudentModel.id == student_id).first()

    if not student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy sinh viên"
        )

    data = [StudentResponse.model_validate(student)]

    return success_response (
        "Lấy chi tiết sinh viên thành công",
        data
    )

def add_student(item: StudentCreate, db: Session):
    new_student = StudentModel(
        full_name = item.full_name,
        class_name = item.class_name,
        email = item.email,
        phone_number = item.phone_number
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    data = [StudentResponse.model_validate(new_student)]

    return success_response (
        "Thêm sinh viên thành công",
        data
    )

def update_student(student_id: int, item: StudentUpdate, db: Session):
    student = db.query(StudentModel).filter(StudentModel.id == student_id).first()

    if not student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy sinh viên"
        )

    student.full_name = item.full_name
    student.class_name = item.class_name
    student.email = item.email
    student.phone_number = item.phone_number

    db.commit()
    db.refresh(student)

    data = [StudentResponse.model_validate(student)]

    return success_response (
        "Cập nhật sinh viên thành công",
        data
    )

def delete_student(student_id: int, db: Session):
    student = db.query(StudentModel).filter(StudentModel.id == student_id).first()

    if not student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy sinh viên"
        )

    db.delete(student)
    db.commit()

    return success_response ("Xoá sinh viên thành công")

def search_student(keyword: str, db: Session):
    students = db.query(StudentModel).filter(StudentModel.class_name.like(f"%{keyword}%")).all()

    if not students:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy sinh viên"
        )

    data = [StudentResponse.model_validate(student) for student in students]

    return success_response (
        "Tìm kiếm sinh viên thành công",
        data
    )
    

