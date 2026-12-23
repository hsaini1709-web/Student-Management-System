
from fastapi import FastAPI
from routers.student_router import router as student_router
from routers.activity_router import router as activity_router

app = FastAPI(
    title="Student Management System",
    description="Student and Activity Management API",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Student Management System API is Running!"
    }


app.include_router(student_router)
app.include_router(activity_router)
