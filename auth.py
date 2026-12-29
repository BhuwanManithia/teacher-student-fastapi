from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlmodel import Session, select
import jwt
import bcrypt
from datetime import datetime, timedelta

import os
from dotenv import load_dotenv
# ... baaki imports same rahenge ...

load_dotenv()

from database import get_session
from models import Teacher, TeacherLogin

# --- JWT Settings ---
SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

security = HTTPBearer()
router = APIRouter(tags=["Auth"])


# --- Token banane wala function ---
def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


# --- Token verify karne wali dependency ---
def get_current_teacher(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    session: Session = Depends(get_session)
):
    token = credentials.credentials

    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token expire ho gaya, dobara login karo")
    except jwt.PyJWTError:
        raise HTTPException(status_code=401, detail="Invalid token")

    teacher_id = payload.get("teacher_id")
    if not teacher_id:
        raise HTTPException(status_code=401, detail="Token mein teacher_id nahi hai")

    teacher = session.get(Teacher, teacher_id)
    if not teacher:
        raise HTTPException(status_code=401, detail="Teacher exist nahi karta")

    return teacher


# --- Login Route ---
@router.post("/login")
def login_teacher(login_data: TeacherLogin, session: Session = Depends(get_session)):
    teachers = session.exec(
        select(Teacher).where(Teacher.name == login_data.name)
    ).all()

    if not teachers:
        raise HTTPException(status_code=404, detail="Teacher not found")

    for teacher in teachers:
        if not teacher.password:
            continue

        is_valid = bcrypt.checkpw(
            login_data.password.encode("utf-8"),
            teacher.password.encode("utf-8")
        )

        if is_valid:
            token = create_access_token(
                data={"sub": teacher.name, "teacher_id": teacher.id}
            )
            return {
                "message": f"Welcome {teacher.name}!",
                "access_token": token,
                "token_type": "bearer"
            }

    raise HTTPException(status_code=401, detail="Invalid password")