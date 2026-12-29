from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
import bcrypt

from database import get_session
from models import Teacher, CreateTeacher, TeacherResponse

router = APIRouter(
    prefix="/teachers",
    tags=["Teachers"]
)


@router.post("", response_model=TeacherResponse)
def create_teacher(teacher: CreateTeacher, session: Session = Depends(get_session)):
    hashed_password = bcrypt.hashpw(
        teacher.password.encode("utf-8"),
        bcrypt.gensalt()
    ).decode("utf-8")

    db_teacher = Teacher(
        name=teacher.name,
        subject=teacher.subject,
        password=hashed_password
    )

    session.add(db_teacher)
    session.commit()
    session.refresh(db_teacher)
    return db_teacher


@router.get("", response_model=list[TeacherResponse])
def get_teachers(session: Session = Depends(get_session)):
    return session.exec(select(Teacher)).all()


@router.get("/{teacher_id}", response_model=TeacherResponse)
def get_teacher(teacher_id: int, session: Session = Depends(get_session)):
    teacher = session.get(Teacher, teacher_id)
    if not teacher:
        raise HTTPException(status_code=404, detail="Teacher not found")
    return teacher