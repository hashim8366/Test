from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.core import Course, Enrollment, User

router = APIRouter(prefix="/enrollments", tags=["enrollments"])


class EnrollmentIn(BaseModel):
    course_id: int


@router.post("")
def enroll(payload: EnrollmentIn, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    course = db.query(Course).filter(Course.id == payload.course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    enr = Enrollment(user_id=user.id, course_id=payload.course_id)
    db.add(enr)
    db.commit()
    db.refresh(enr)
    return enr


@router.get("/my-courses")
def my_courses(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    return db.query(Enrollment).filter(Enrollment.user_id == user.id).all()


@router.get("/{enrollment_id}")
def enrollment_detail(enrollment_id: int, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    enr = db.query(Enrollment).filter(Enrollment.id == enrollment_id, Enrollment.user_id == user.id).first()
    if not enr:
        raise HTTPException(status_code=404, detail="Enrollment not found")
    return enr


@router.put("/{enrollment_id}/cancel")
def cancel(enrollment_id: int, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    enr = db.query(Enrollment).filter(Enrollment.id == enrollment_id, Enrollment.user_id == user.id).first()
    if not enr:
        raise HTTPException(status_code=404, detail="Enrollment not found")
    enr.status = "cancelled"
    db.commit()
    return {"message": "Enrollment cancelled"}


@router.get("/{enrollment_id}/progress")
def progress(enrollment_id: int, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    enr = db.query(Enrollment).filter(Enrollment.id == enrollment_id, Enrollment.user_id == user.id).first()
    if not enr:
        raise HTTPException(status_code=404, detail="Enrollment not found")
    return {"enrollment_id": enr.id, "progress_pct": enr.progress_pct}
