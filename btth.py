from fastapi import FastAPI
from pydantic import BaseModel
courses = [
    {
        "id": 1,
        "name": "Python Basic",
        "category": "backend",
        "price": 3000000,
        "mode": "online"
    },
    {
        "id": 2,
        "name": "Java Web",
        "category": "backend",
        "price": 5000000,
        "mode": "offline"
    },
    {
        "id": 3,
        "name": "Web Frontend",
        "category": "frontend",
        "price": 4000000,
        "mode": "online"
    }
]
app = FastAPI()
@app.get("/courses")
def get_courses():
    return{
        "mess": "Lấy danh sách khóa học thành công",
        "data": courses
    }
@app.get("/courses/search")
def search_courses(mode: str = None, category: str = None):
    result = courses
    if mode:
        data = []
        for i in result:
            if i["mode"].lower() == mode.lower():
                data.append(i)
        result = data
    if category:
        data = []
        for i in result:
            if i["category"].lower() == category.lower():
                data.append(i)
        result = data
    return {
        "mess": "Lấy dữ liệu thành công",
        "data": result
    }
@app.get("/courses/{course_id}")
def get_course(course_id: int):
    for i in courses:
        if i["id"] == course_id:
            return {
                "mess": "Tìm thấy khóa học",
                "data": i
            }
    return {
        "mess": "Không tìm thấy khóa học",
        "data": []
    }
class Course(BaseModel):
    id: int
    name: str
    category: str
    price: int
    mode: str
@app.post("/courses")
def create_course(course: Course):
    new_course = {
        "id": course.id,
        "name": course.name,
        "category": course.category,
        "price": course.price,
        "mode": course.mode
    }
    courses.append(new_course)
    return {
        "message": "Thêm khóa học thành công",
        "data": new_course
    }