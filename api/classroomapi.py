# ### 9.5 Classroom APIs

# | Method | Endpoint | Purpose |
# |---|---|---|
# | POST | /api/classrooms | Create classroom |
# | GET | /api/classrooms | List classrooms |
# | GET | /api/classrooms/{classroom_id} | Classroom details |
# | PUT | /api/classrooms/{classroom_id} | Update classroom |

#| DELETE | /api/classrooms/{class_id} | Delete/deactivate classroom |


from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, EmailStr, HttpUrl
from typing import Optional
import json
from pathlib import Path

router = APIRouter(prefix="/api/classrooms", tags=["classrooms"])

class Classroom(BaseModel):
    classroom_name: str
    grade: int
    section: str
    academic_year: str
    classroom_code: str
    program: str
    description: str
    class_teacher_id: str
    subject_ids: list[str]

class ClassroomUpdate(BaseModel):
    classroom_name: Optional[str]=None
    grade: Optional[int]=None
    section: Optional[str]=None
    academic_year: Optional[str]=None
    classroom_code: Optional[str]=None
    program: Optional[str]=None
    description: Optional[str]=None
    class_teacher_id: Optional[str]=None
    subject_ids: Optional[list[str]]=None

data_file = Path(__file__).resolve().parent.parent / "Json-files" / "classroom.json"


def read_data():
    if not data_file.exists():
        return []

    try:
        with data_file.open("r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        raise HTTPException(
            status_code=500,
            detail="Invalid JSON data"
        )


def write_data(data):
    with data_file.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def get_next_id():
    data = read_data()

    if not data:
        return 1

    return max(
        (item.get("id", 0) for item in data),
        default=0
    ) + 1


@router.get("/")
def root():
    return {"message": "Welcome to classroom APIs"}


@router.post("/add-classroom", status_code=201)
def add_classroom(classroom: Classroom):

    current_data = read_data()

    new_classroom = {
        "id": get_next_id(),
        **classroom.model_dump(mode="json")
    }

    current_data.append(new_classroom)

    try:
        write_data(current_data)

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Failed to save data"
        )

    return {
        "message": "classroom added successfully",
        "classroom": new_classroom
    }
@router.get("/classrooms-list")
def list_classrooms():
        data = read_data()
        return {"classrooms": data}
@router.get("/{classroom_id}")
def get_classroom(classroom_id: int):
        data = read_data()
        classroom = next((item for item in data if item.get("id") == classroom_id), None)

        if not classroom:
            raise HTTPException(
                status_code=404,
                detail="classroom not found"
            )

        return {"classroom": classroom}
@router.put("/update-classroom/{classroom_id}")
def update_classroom(classroom_id: int, classroom: ClassroomUpdate):
        data = read_data()
        index = next((i for i, item in enumerate(data) if item.get("id") == classroom_id), None)

        if index is None:
            raise HTTPException(
                status_code=404,
                detail="classroom not found"
            )

        updated_classroom = {
            "id": classroom_id,
            **classroom.model_dump(mode="json")
        }

        data[index] = updated_classroom

        try:
            write_data(data)

        except Exception:
            raise HTTPException(
                status_code=500,
                detail="Failed to update data"
            )

        return {
            "message": "classroom updated successfully",
            "classroom": updated_classroom
        }
@router.delete("/delete-classroom/{classroom_id}")
def delete_classroom(classroom_id: int):
        data = read_data()
        index = next((i for i, item in enumerate(data) if item.get("id") == classroom_id), None)

        if index is None:
            raise HTTPException(
                status_code=404,
                detail="classroom not found"
            )

        deleted_classroom = data.pop(index)

        try:
            write_data(data)

        except Exception:
            raise HTTPException(
                status_code=500,
                detail="Failed to delete data"
            )

        return {
            "message": "classroom deleted successfully",
            "classroom": deleted_classroom
        }
