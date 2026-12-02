from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, EmailStr, HttpUrl
from typing import Optional
import json
from pathlib import Path


router=APIRouter(prefix="/api/Teachers", tags=["Teachers"])
class Teacher(BaseModel):
    full_name: str
    email: EmailStr
    phone: str
    date_of_birth: str
    gender: str
    address: str
    employee_id: str
    designation: str
    qualification: str
    specialization: str
    experience_year: int
    joining_date: str
    classroom_ids: list[str]
    subjects_ids: list[str]
    password: str
    
class TeachearUpdate(BaseModel):
    full_name: Optional[str]=None
    email: Optional[EmailStr]=None
    phone: Optional[str]=None
    date_of_birth: Optional[str]=None
    gender: Optional[str]=None
    address: Optional[str]=None
    employee_id: Optional[str]=None
    designation: Optional[str]=None
    qualification: Optional[str]=None
    specialization: Optional[str]=None
    experience_year: Optional[str]=None
    joining_date: Optional[str]=None
    classroom_ids: Optional[list[str]]=None
    subjects_ids: Optional[list[str]]=None
    password: Optional[str]=None

data_file=Path(__file__).resolve().parent.parent /"json-files"/ "teacher.json"
def read_data():
    if not data_file.exists():
        return []
    
    try: 
        with data_file.open("r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        raise HTTPException(
            status_code=500,
            detail="Invalid Json Data"
        )
def write_data(data):
    with data_file.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def get_next_id():
    data=read_data()
    if not data:
        return 1
    return max(
        (item.get("id", 0) for item in data),
        default=0
    ) + 1


@router.get("/")
def root():
    return {"message": "Welcome to teacher APIs"}


@router.post("/add-teacher", status_code=201)
def add_teacher(teacher: Teacher):

    current_data = read_data()

    new_teacher = {
        "id": get_next_id(),
        **teacher.model_dump(mode="json")
    }

    current_data.append(new_teacher)

    try:
        write_data(current_data)

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Failed to save data"
        )

    return {
        "message": "teacher added successfully",
        "teacher": new_teacher
    }
@router.get("/teachers-list")
def list_teachers():
        data = read_data()
        return {"teachers": data}
@router.get("/{teacher_id}")
def get_teacher(teacher_id: int):
        data = read_data()
        teacher = next((item for item in data if item.get("id") == teacher_id), None)

        if not teacher:
            raise HTTPException(
                status_code=404,
                detail="teacher not found"
            )

        return {"teacher": teacher}
@router.put("/update-teacher/{teacher_id}")
def update_teacher(teacher_id: int, teacher: TeachearUpdate):
        data = read_data()
        index = next((i for i, item in enumerate(data) if item.get("id") == teacher_id), None)

        if index is None:
            raise HTTPException(
                status_code=404,
                detail="teacher not found"
            )

        updated_teacher = {
            "id": teacher_id,
            **teacher.model_dump(mode="json")
        }

        data[index] = updated_teacher

        try:
            write_data(data)

        except Exception:
            raise HTTPException(
                status_code=500,
                detail="Failed to update data"
            )

        return {
            "message": "teacher updated successfully",
            "teacher": updated_teacher
        }
@router.delete("/delete-teacher/{teacher_id}")
def delete_teacher(teacher_id: int):
        data = read_data()
        index = next((i for i, item in enumerate(data) if item.get("id") == teacher_id), None)

        if index is None:
            raise HTTPException(
                status_code=404,
                detail="teacher not found"
            )

        deleted_teacher = data.pop(index)

        try:
            write_data(data)

        except Exception:
            raise HTTPException(
                status_code=500,
                detail="Failed to delete data"
            )

        return {
            "message": "teacher deleted successfully",
            "teacher": deleted_teacher
        }

