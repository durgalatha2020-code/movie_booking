from fastapi import FastAPI, Depends, HTTPException, Form, Request
from fastapi.responses import RedirectResponse
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import sessionmaker, declarative_base, Session
from pydantic import BaseModel
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from typing import Optional
# ==============================
# DATABASE CONFIG
# ==============================
from dotenv import load_dotenv
import os

load_dotenv()
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_NAME = os.getenv("DB_NAME", "bookstore")

if not DB_PASSWORD:
    raise ValueError("DB_PASSWORD environment variable is required. Please set it in .env file.")

DATABASE_URL = f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}/{DB_NAME}"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()

# ==============================
# MODEL
# ==============================
class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100))
    age = Column(Integer)
    department = Column(String(100))
    marks = Column(Float)

# Create table
Base.metadata.create_all(bind=engine)

# ==============================
# SCHEMA
# ==============================
class StudentCreate(BaseModel):
    name: str
    age: int
    department: str
    marks: float

class StudentResponse(StudentCreate):
    id: int

    class Config:
        from_attributes = True

# ==============================
# FASTAPI APP
# ==============================
app = FastAPI()

# ==============================
# DB DEPENDENCY
# ==============================
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
templates = Jinja2Templates(directory="templates")

app.mount("/static", StaticFiles(directory="static"), name="static")
# ==============================
# CRUD APIs
# ==============================
@app.get("/")
def home(request: Request, db: Session = Depends(get_db), edit_id: int | None = None):
    students = db.query(Student).all()
    edit_student = None
    if edit_id is not None:
        edit_student = db.query(Student).filter(Student.id == edit_id).first()
    return templates.TemplateResponse(request, "index.html", {
        "request": request,
        "students": students,
        "edit_student": edit_student,
    })

@app.get("/edit/{student_id}")
def edit_student_page(request: Request, student_id: int, db: Session = Depends(get_db)):
    students = db.query(Student).all()
    edit_student = db.query(Student).filter(Student.id == student_id).first()
    return templates.TemplateResponse(request, "index.html", {
        "request": request,
        "students": students,
        "edit_student": edit_student,
    })

@app.post("/students/form")
def create_student_form(
    request: Request,
    name: str = Form(...),
    age: int = Form(...),
    department: str = Form(...),
    marks: float = Form(...),
    db: Session = Depends(get_db),
):
    new_student = Student(name=name, age=age, department=department, marks=marks)
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return RedirectResponse(url="/", status_code=303)

@app.post("/students/edit/{student_id}")
def update_student_form(
    student_id: int,
    name: str = Form(...),
    age: int = Form(...),
    department: str = Form(...),
    marks: float = Form(...),
    db: Session = Depends(get_db),
):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    student.name = name
    student.age = age
    student.department = department
    student.marks = marks
    db.commit()
    db.refresh(student)
    return RedirectResponse(url="/", status_code=303)

@app.get("/delete/{student_id}")
def delete_student_page(student_id: int, db: Session = Depends(get_db)):
    student = db.query(Student).filter(Student.id == student_id).first()
    if student:
        db.delete(student)
        db.commit()
    return RedirectResponse(url="/", status_code=303)

# Create Student
@app.post("/students", response_model=StudentResponse)
def create_student(student: StudentCreate, db: Session = Depends(get_db)):
    new_student = Student(**student.dict())
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return new_student


# Get All Students
@app.get("/students", response_model=list[StudentResponse])
def get_students(db: Session = Depends(get_db)):
    return db.query(Student).all()


# Get Student by ID
@app.get("/students/{student_id}", response_model=StudentResponse)
def get_student(student_id: int, db: Session = Depends(get_db)):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student


# Update Student
@app.put("/students/{student_id}", response_model=StudentResponse)
def update_student(student_id: int, updated: StudentCreate, db: Session = Depends(get_db)):
    student = db.query(Student).filter(Student.id == student_id).first()
    
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    student.name = updated.name
    student.age = updated.age
    student.department = updated.department
    student.marks = updated.marks

    db.commit()
    db.refresh(student)
    return student


# Delete Student
@app.delete("/students/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):
    student = db.query(Student).filter(Student.id == student_id).first()
    
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    db.delete(student)
    db.commit()

    return {"message": "Student deleted successfully"}