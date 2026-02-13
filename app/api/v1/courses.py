from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.api.deps import require_roles
from app.db.session import get_db
from app.models.core import Course

router = APIRouter(prefix="/courses", tags=["courses"])


class CourseIn(BaseModel):
    title_ar: str
    title_en: str
    course_type: str
    category: str
    price_sar: float


@router.get("")
def list_courses(db: Session = Depends(get_db)):
    return db.query(Course).all()


@router.get("/{course_id}")
def get_course(course_id: int, db: Session = Depends(get_db)):
    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    return course


@router.post("")
def create_course(payload: CourseIn, db: Session = Depends(get_db), _=Depends(require_roles("platform_admin", "instructor"))):
    course = Course(**payload.model_dump())
    db.add(course)
    db.commit()
    db.refresh(course)
    return course


@router.put("/{course_id}")
def update_course(course_id: int, payload: CourseIn, db: Session = Depends(get_db), _=Depends(require_roles("platform_admin", "instructor"))):
    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    for key, value in payload.model_dump().items():
        setattr(course, key, value)
    db.commit()
    db.refresh(course)
    return course


@router.delete("/{course_id}")
def delete_course(course_id: int, db: Session = Depends(get_db), _=Depends(require_roles("platform_admin"))):
    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    db.delete(course)
    db.commit()
    return {"message": "Course deleted"}


@router.get("/{course_id}/curriculum")
def course_curriculum(course_id: int):
    return {"course_id": course_id, "curriculum": []}


@router.get("/{course_id}/students")
def course_students(course_id: int, _=Depends(require_roles("instructor", "platform_admin"))):
    return {"course_id": course_id, "students": []}
