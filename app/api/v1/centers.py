from fastapi import APIRouter

router = APIRouter(prefix="/centers", tags=["centers"])


@router.get("")
def list_centers():
    return []


@router.get("/{center_id}")
def center_detail(center_id: int):
    return {"center_id": center_id}


@router.get("/{center_id}/courses")
def center_courses(center_id: int):
    return {"center_id": center_id, "courses": []}


@router.get("/{center_id}/schedule")
def center_schedule(center_id: int):
    return {"center_id": center_id, "schedule": []}
