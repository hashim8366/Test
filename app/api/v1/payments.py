from fastapi import APIRouter

router = APIRouter(prefix="/payments", tags=["payments"])


@router.post("/initiate")
def initiate_payment():
    return {"status": "pending", "provider": "mada"}


@router.post("/verify")
def verify_payment():
    return {"status": "paid"}


@router.get("/history")
def payment_history():
    return []


@router.post("/refund")
def refund_payment():
    return {"status": "refunded"}
