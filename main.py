from fastapi import FastAPI
from api.schoolapi import router as school_router
from api.studentapi import router as student_router
from api.teacherapi import router as teacher_router
from api.classroomapi import router as classroom_router
from api.assignmentapi import router as assignment_router

app=FastAPI(title="School and Student APIs", version="1.0.0")

app.include_router(school_router)
app.include_router(student_router)  
app.include_router(teacher_router)
app.include_router(classroom_router)
app.include_router(assignment_router)
__all__ = ["app"]
