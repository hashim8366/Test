from fastapi import APIRouter

router = APIRouter(prefix="/assessments", tags=["assessments"])


@router.get("/{assessment_id}")
def get_assessment(assessment_id: int):
    return {"assessment_id": assessment_id, "title": "Mock Test"}


@router.post("/{assessment_id}/submit")
def submit_assessment(assessment_id: int):
    return {"assessment_id": assessment_id, "message": "Submitted"}


@router.get("/{assessment_id}/results")
def results(assessment_id: int):
    return {"assessment_id": assessment_id, "score": 0}


@router.get("/{assessment_id}/analytics")
def analytics(assessment_id: int):
    return {"assessment_id": assessment_id, "analytics": {}}
