from fastapi import FastAPI
from sqlmodel import SQLModel
from fastapi.middleware.cors import CORSMiddleware

from database import engine
from auth import router as auth_router
from teachers import router as teachers_router
from students import router as students_router
import models  # zaroori hai taaki tables register ho jaayein
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],       # Abhi sabhi origins allow (testing ke liye)
    allow_credentials=True,
    allow_methods=["*"],       # GET, POST, PUT, DELETE sab allow
    allow_headers=["*"],       # Headers (jaise Authorization) allow
)

@app.on_event("startup")
def on_startup():
    SQLModel.metadata.create_all(engine)


app.include_router(auth_router)
app.include_router(teachers_router)
app.include_router(students_router)