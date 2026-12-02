# ### 9.6 Assignment APIs

# | Method | Endpoint | Purpose |
# |---|---|---|
# | POST | /api/assignments | Create assignment |
# | GET | /api/assignments | List assignments |
# | GET | /api/assignments/{assignment_id} | Assignment details |
# | PUT | /api/assignments/{assignment_id} | Update assignment |
# | DELETE | /api/assignments/{assignment_id} | Delete assignment |

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, EmailStr, HttpUrl
from typing import Optional
import json
from pathlib import Path

router = APIRouter(prefix="/api/assignments", tags=["assignments"])

class Assignment(BaseModel):
    title: str
    description: str
    instructions: str
    assignment_type: str
    difficulty_level: str
    classroom_id: str
    subject_id: str
    topic: str
    programming_language: str
    starter_code: str
    start_date: str
    due_date: str
    total_marks: int
    allow_late_submission: Optional[bool] = False
    max_attempts: int
    show_results_immediately: Optional[bool] = True
    show_test_case_details: Optional[bool] = False

class AssignmentUpdate(BaseModel):
    title: Optional[str]=None
    description: Optional[str]=None
    instructions: Optional[str]=None
    assignment_type: Optional[str]=None
    difficulty_level: Optional[str]=None
    classroom_id: Optional[str]=None
    subject_id: Optional[str]=None
    topic: Optional[str]=None
    programming_language: Optional[str]=None
    starter_code: Optional[str]=None
    start_date: Optional[str]=None
    due_date: Optional[str]=None
    total_marks: Optional[int]=None
    allow_late_submission: Optional[bool] = False
    max_attempts: Optional[int]=None
    show_results_immediately: Optional[bool] = True
    show_test_case_details: Optional[bool] = False
    


data_file = Path(__file__).resolve().parent.parent / "Json-files" / "assignment.json"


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
    return {"message": "Welcome to assignment APIs"}


@router.post("/add-assignment", status_code=201)
def add_assignment(assignment: Assignment):

    current_data = read_data()

    new_assignment = {
        "id": get_next_id(),
        **assignment.model_dump(mode="json")
    }

    current_data.append(new_assignment)

    try:
        write_data(current_data)

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Failed to save data"
        )

    return {
        "message": "assignment added successfully",
        "assignment": new_assignment
    }
@router.get("/assignments-list")
def list_assignments():
        data = read_data()
        return {"assignments": data}
@router.get("/{assignment_id}")
def get_assignment(assignment_id: int):
        data = read_data()
        assignment = next((item for item in data if item.get("id") == assignment_id), None)

        if not assignment:
            raise HTTPException(
                status_code=404,
                detail="assignment not found"
            )

        return {"assignment": assignment}
@router.put("/update-assignment/{assignment_id}")
def update_assignment(assignment_id: int, assignment: AssignmentUpdate):
        data = read_data()
        index = next((i for i, item in enumerate(data) if item.get("id") == assignment_id), None)

        if index is None:
            raise HTTPException(
                status_code=404,
                detail="assignment not found"
            )

        updated_assignment = {
            "id": assignment_id,
            **assignment.model_dump(mode="json")
        }

        data[index] = updated_assignment

        try:
            write_data(data)

        except Exception:
            raise HTTPException(
                status_code=500,
                detail="Failed to update data"
            )

        return {
            "message": "assignment updated successfully",
            "assignment": updated_assignment
        }
@router.delete("/delete-assignment/{assignment_id}")
def delete_assignment(assignment_id: int):
        data = read_data()
        index = next((i for i, item in enumerate(data) if item.get("id") == assignment_id), None)

        if index is None:
            raise HTTPException(
                status_code=404,
                detail="assignment not found"
            )

        deleted_assignment = data.pop(index)

        try:
            write_data(data)

        except Exception:
            raise HTTPException(
                status_code=500,
                detail="Failed to delete data"
            )

        return {
            "message": "assignment deleted successfully",
            "assignment": deleted_assignment
        }
