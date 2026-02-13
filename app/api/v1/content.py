from fastapi import APIRouter

router = APIRouter(prefix="", tags=["content"])


@router.get("/courses/{course_id}/content")
def course_content(course_id: int):
    return {"course_id": course_id, "items": []}


@router.get("/content/{content_id}/video-url")
def content_video_url(content_id: int):
    return {"content_id": content_id, "signed_url": "https://oss-example/video.mp4"}


@router.post("/content/{content_id}/progress")
def update_content_progress(content_id: int):
    return {"content_id": content_id, "message": "Progress updated"}


@router.get("/content/{content_id}/quiz")
def content_quiz(content_id: int):
    return {"content_id": content_id, "questions": []}
