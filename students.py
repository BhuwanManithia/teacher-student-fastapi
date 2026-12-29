from fastapi import APIRouter, Depends
from sqlmodel import Session, select

from database import get_session
from models import Student, StudentCreate, Teacher
from auth import get_current_teacher

router = APIRouter(
    prefix="/students",
    tags=["Students"]
)


@router.post("")
def create_students(
    student: StudentCreate,
    session: Session = Depends(get_session),
    current_teacher: Teacher = Depends(get_current_teacher)
):
    db_student = Student(**student.model_dump())
    session.add(db_student)
    session.commit()
    session.refresh(db_student)
    return db_student


@router.get("")
def get_students(session: Session = Depends(get_session)):
    return session.exec(select(Student)).all()


@router.get("/with-teacher")
def get_students_with_teacher(session: Session = Depends(get_session)):
    statement = select(Student, Teacher).join(Teacher)
    results = session.exec(statement).all()
    return [
        {
            "student_name": student.name,
            "teacher_name": teacher.name,
            "teacher_subject": teacher.subject,
        }
        for student, teacher in results
    ]