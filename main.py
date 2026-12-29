from fastapi import FastAPI
from sqlmodel import SQLModel

from database import engine
from auth import router as auth_router
from teachers import router as teachers_router
from students import router as students_router
import models  # zaroori hai taaki tables register ho jaayein

app = FastAPI()


@app.on_event("startup")
def on_startup():
    SQLModel.metadata.create_all(engine)


app.include_router(auth_router)
app.include_router(teachers_router)
app.include_router(students_router)