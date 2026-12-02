# ### 9.3 Student APIs

# | Method | Endpoint | Purpose |
# |---|---|---|
# | POST | /api/students | Register student |
# | GET | /api/students | List students |
# | GET | /api/students/{student_id} | Student details |
# | PUT | /api/students/{student_id} | Update student |
# | DELETE | /api/students/{student_id} | Deactivate student |

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, EmailStr
import json
from pathlib import Path
from typing import Optional

router = APIRouter(prefix="/api/students", tags=["students"])


class Student(BaseModel):
    full_name: str
    date_of_birth: str
    gender: str
    email: EmailStr
    phone: str
    address: str
    guardian_name: str
    guardian_phone: str
    classroom_id: str
    grade: int
    roll_number: str
    academic_year: str
    password: str
    is_active:bool=True

class studentUpdate(BaseModel):
    full_name: Optional[str]=None
    date_of_birth: Optional[str]=None
    gender: Optional[str]=None
    email: Optional[EmailStr]=None
    phone: Optional[str]=None
    address: Optional[str]=None
    guardian_name: Optional[str]=None
    guardian_phone: Optional[str]=None
    classroom_id: Optional[str]=None
    grade: Optional[int]=None
    roll_number: Optional[str]=None
    academic_year: Optional[str]=None
    password: Optional[str]=None
    is_active=Optional[bool]=True


data_file = Path(__file__).resolve().parent.parent / "Json-files" / "student.json"


def read_data():
    if not data_file.exists():
        return []

    try:
        with data_file.open("r", encoding="utf-8") as file:
            data = json.load(file)
    except json.JSONDecodeError as error:
        raise HTTPException(status_code=500, detail="Invalid student JSON data") from error

    if not isinstance(data, list):
        raise HTTPException(status_code=500, detail="Student data must be a JSON array")

    return data


def write_data(data):
    with data_file.open("w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)


def get_next_id(data):
    return max((student.get("id", 0) for student in data), default=0) + 1

@router.get("/")
def root():
    return {"message": "Welcome to Student APIs"}

@router.post("/add-student", status_code=201)
def create_student(student: Student):
    data = read_data()
    email = str(student.email)

    if any(item.get("email", "").casefold() == email.casefold() for item in data):
        raise HTTPException(status_code=409, detail="A student with this email already exists")

    new_student = {
        "id": get_next_id(data),
        **student.model_dump(mode="json"),
    }
    data.append(new_student)
    write_data(data)

    return {"message": "Student registered successfully", "student": new_student}


@router.get("/students-list")
def list_students():
    return {"students": read_data()}


@router.get("/{student_id}")
def get_student(student_id: int):
    student = next((item for item in read_data() if item.get("id") == student_id), None)

    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    return {"student": student}


@router.put("/update-student/{student_id}")
def update_student(student_id: int, student: studentUpdate):
    data = read_data()
    index = next(
        (index for index, item in enumerate(data) if item.get("id") == student_id),
        None,
    )

    if index is None:
        raise HTTPException(status_code=404, detail="Student not found")

    email = str(student.email)
    if any(
        item.get("id") != student_id
        and item.get("email", "").casefold() == email.casefold()
        for item in data
    ):
        raise HTTPException(status_code=409, detail="A student with this email already exists")

    updated_student = {
        "id": student_id,
        **student.model_dump(mode="json"),
    }
    data[index] = updated_student
    write_data(data)

    return {"message": "Student updated successfully", "student": updated_student}


@router.delete("/delete-student/{student_id}")
def deactivate_student(student_id: int):
    data = read_data()
    student = next((item for item in data if item.get("id") == student_id), None)

    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    student["is_active"] = False
    write_data(data)

    return {"message": "Student deactivated successfully", "student": student}