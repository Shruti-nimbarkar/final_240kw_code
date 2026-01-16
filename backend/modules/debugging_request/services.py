# backend/modules/debugging_request/services.py

from sqlalchemy.orm import Session
from .models import DebuggingRequest, DebuggingProduct, DebuggingDocument, IssueReview


def start_debugging_request(db: Session):
    req = DebuggingRequest(status="draft")
    db.add(req)
    db.commit()
    db.refresh(req)
    return req


def get_request(db: Session, request_id: int):
    req = db.get(DebuggingRequest, request_id)
    if not req:
        return None

    product = db.query(DebuggingProduct).filter_by(
        debugging_request_id=request_id
    ).first()

    return {
        "id": req.id,
        "name": product.product_name if product else f"Debugging #{req.id}",
        "service": "Product Debugging",
        "status": req.status
    }


def list_debugging_requests(db: Session):
    requests = db.query(DebuggingRequest).all()
    return [
        {
            "id": r.id,
            "name": f"Debugging #{r.id}",
            "service": "Product Debugging",
            "status": r.status
        }
        for r in requests
    ]


def save_product_details(db: Session, request_id: int, payload):
    req = db.get(DebuggingRequest, request_id)
    if not req:
        raise ValueError("Request not found")

    row = db.query(DebuggingProduct).filter_by(
        debugging_request_id=request_id
    ).first()

    if not row:
        row = DebuggingProduct(debugging_request_id=request_id)
        db.add(row)

    for k, v in payload.dict().items():
        setattr(row, k, v)

    db.commit()


def save_documents(db: Session, request_id: int, docs):
    pass


def save_issue_review(db: Session, request_id: int, payload):
    record = IssueReview(debugging_request_id=request_id, data=payload.data)
    db.add(record)
    db.commit()


def submit_request(db: Session, request_id: int):
    req = db.get(DebuggingRequest, request_id)
    if not req:
        raise ValueError("Request not found")

    req.status = "under_review"
    db.commit()


def get_full_request(db: Session, request_id: int):
    req = db.get(DebuggingRequest, request_id)
    if not req:
        return None

    return {
        "debugging_request": {
            "id": req.id,
            "status": req.status
        }
    }
