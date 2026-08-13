from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
import models, schemas

router = APIRouter(prefix="/students", tags=["Students"])

@router.get("", response_model=dict)
def get_students(db: Session = Depends(get_db)):
    students = db.query(models.Student).all()
    return {"statusCode": 200, "message": "Thành công", "data": students, "error": None}

@router.post("", status_code=201)
def create_student(student: schemas.StudentCreate, db: Session = Depends(get_db)):
    # Logic kiểm tra lớp
    classroom = db.query(models.Classroom).filter(models.Classroom.id == student.class_id).first()
    if not classroom:
        raise HTTPException(status_code=404, detail="Lớp không tồn tại")
    
    if classroom.status != "active":
        raise HTTPException(status_code=409, detail="Lớp không hoạt động")
        
    count = db.query(models.Student).filter(models.Student.class_id == student.class_id).count()
    if count >= classroom.max_students:
        raise HTTPException(status_code=409, detail="Lớp đã đầy")

    new_student = models.Student(**student.model_dump())
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return {"statusCode": 201, "message": "Thêm thành công", "data": new_student, "error": None}