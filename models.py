from sqlmodel import SQLModel, Field, Relationship


class Teacher(SQLModel, table=True):
    id: int | None = Field(primary_key=True, default=None)
    name: str
    subject: str
    password: str | None = Field(default=None)
    students: list["Student"] = Relationship(back_populates="teacher")


class Student(SQLModel, table=True):
    id: int | None = Field(primary_key=True, default=None)
    name: str
    age: int
    teacher_id: int = Field(foreign_key="teacher.id")
    teacher: "Teacher" = Relationship(back_populates="students")


class StudentCreate(SQLModel):
    name: str
    age: int
    teacher_id: int


class CreateTeacher(SQLModel):
    name: str
    subject: str
    password: str


class TeacherResponse(SQLModel):
    id: int
    name: str
    subject: str


class TeacherLogin(SQLModel):
    name: str
    password: str