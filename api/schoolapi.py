# ### 9.2 School APIs

# | Method | Endpoint | Purpose |
# |---|---|---|
# | POST | /api/schools | Create school |
# | GET | /api/schools | List schools |
# | GET | /api/schools/{school_id} | School details |
# | PUT | /api/schools/{school_id} | Update school |
# | DELETE | /api/schools/{school_id} | Delete/deactivate school |



from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, EmailStr, HttpUrl
from typing import Optional
import json
from pathlib import Path

router = APIRouter(prefix="/api/schools", tags=["schools"])

class School(BaseModel):
    name: str
    code: str
    email: EmailStr
    phone: str
    address: str
    city: str
    district: str
    province: str
    country: Optional[str] = "Nepal"
    postal_code: str
    website: Optional[HttpUrl] = None
    establish_year: Optional[int] = None
    is_active: Optional[bool] = True
    
class SchoolUpdate(BaseModel):
    name: Optional[str] = None
    code: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    address: Optional[str] = None
    city: Optional[str] = None
    district: Optional[str] = None
    province: Optional[str] = None
    country: Optional[str] = "Nepal"
    postal_code: Optional[str] = None
    website: Optional[HttpUrl] = None
    establish_year: Optional[int] = None
    is_active: Optional[bool] = True

data_file = Path(__file__).resolve().parent.parent / "Json-files" / "school.json"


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
    return {"message": "Welcome to School APIs"}


@router.post("/add-school", status_code=201)
def add_school(school: School):

    current_data = read_data()

    new_school = {
        "id": get_next_id(),
        **school.model_dump(mode="json")
    }

    current_data.append(new_school)

    try:
        write_data(current_data)

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Failed to save data"
        )

    return {
        "message": "School added successfully",
        "school": new_school
    }
@router.get("/schools-list")
def list_schools():
        data = read_data()
        return {"schools": data}
@router.get("/{school_id}")
def get_school(school_id: int):
        data = read_data()
        school = next((item for item in data if item.get("id") == school_id), None)

        if not school:
            raise HTTPException(
                status_code=404,
                detail="School not found"
            )

        return {"school": school}
@router.put("/update-school/{school_id}")
def update_school(school_id: int, school: SchoolUpdate):
        data = read_data()
        index = next((i for i, item in enumerate(data) if item.get("id") == school_id), None)

        if index is None:
            raise HTTPException(
                status_code=404,
                detail="School not found"
            )

        updated_school = {
            "id": school_id,
            **school.model_dump(mode="json")
        }

        data[index] = updated_school

        try:
            write_data(data)

        except Exception:
            raise HTTPException(
                status_code=500,
                detail="Failed to update data"
            )

        return {
            "message": "School updated successfully",
            "school": updated_school
        }
@router.delete("/delete-school/{school_id}")
def delete_school(school_id: int):
        data = read_data()
        index = next((i for i, item in enumerate(data) if item.get("id") == school_id), None)

        if index is None:
            raise HTTPException(
                status_code=404,
                detail="School not found"
            )

        deleted_school = data.pop(index)

        try:
            write_data(data)

        except Exception:
            raise HTTPException(
                status_code=500,
                detail="Failed to delete data"
            )

        return {
            "message": "School deleted successfully",
            "school": deleted_school
        }

