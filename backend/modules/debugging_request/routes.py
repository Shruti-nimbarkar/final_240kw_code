# backend/modules/debugging_request/routes.py

from fastapi import APIRouter, Depends, UploadFile, File, Form, HTTPException
from sqlalchemy.orm import Session
from typing import List
import json
from core.database import get_db
from . import services, schemas
from .models import DebuggingRequest

router = APIRouter(prefix="/debugging-request", tags=["Debugging"])


# ---------------- DASHBOARD ----------------
@router.get("/")
def list_debugging_requests(db: Session = Depends(get_db)):
    return services.list_debugging_requests(db)


# ---------------- CREATE ----------------
@router.post("/")
def start_request(db: Session = Depends(get_db)):
    return services.start_debugging_request(db)


# ---------------- BASIC ----------------
@router.get("/{request_id}")
def get_request(request_id: int, db: Session = Depends(get_db)):
    data = services.get_request(db, request_id)
    if not data:
        raise HTTPException(404, "Request not found")
    return data


# ---------------- FULL ----------------
@router.get("/{request_id}/full")
def get_full_request(request_id: int, db: Session = Depends(get_db)):
    data = services.get_full_request(db, request_id)
    if not data:
        raise HTTPException(404, "Request not found")
    return data


# ---------------- PRODUCT ----------------
@router.post("/{request_id}/product")
def save_product(request_id: int, payload: schemas.DebuggingProductSchema, db: Session = Depends(get_db)):
    services.save_product_details(db, request_id, payload)
    return {"status": "saved"}


# ---------------- DOCUMENTS ----------------
@router.post("/{request_id}/documents")
def upload_documents(request_id: int, files: List[UploadFile] = File(...), db: Session = Depends(get_db)):
    services.save_documents(db, request_id, [])
    return {"status": "saved"}


# ---------------- ISSUE REVIEW ----------------
@router.post("/{request_id}/issue-review")
def save_issue_review(
    request_id: int,
    data: str = Form(...),
    db: Session = Depends(get_db),
):
    payload = schemas.IssueReviewSchema(data=json.loads(data), reports=[])
    services.save_issue_review(db, request_id, payload)
    return {"status": "saved"}


# ---------------- SUBMIT ----------------
@router.post("/{request_id}/submit")
def submit_request(request_id: int, db: Session = Depends(get_db)):
    services.submit_request(db, request_id)
    return {"status": "submitted"}
