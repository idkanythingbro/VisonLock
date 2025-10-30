from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
import numpy as np
import os
from app.services.face_service import verify_face
from app.ml_model.model_utils import extract_embedding

from sqlalchemy.orm import Session
from app.api.deps import get_current_username
from app.ml_model.model_utils import extract_embedding
from app.models.user import User
from app.core.database import get_db

router = APIRouter()

#EMBEDDINGS_DIR = "app/ml_model/embeddings"


@router.post("/verify")
async def verify_uploaded_face(
    file: UploadFile = File(...),
    username: str = Depends(get_current_username),
    db: Session = Depends(get_db)
):
    image_bytes = await file.read()
    # from app.services.face_service import verify_face
    return verify_face(image_bytes, db, username)


@router.post("/enroll")
async def enroll_face(
    file: UploadFile = File(...),
    username: str = Depends(get_current_username),
    db: Session = Depends(get_db)
):
    image_bytes = await file.read()
    embedding = extract_embedding(image_bytes)
    if embedding is None:
        raise HTTPException(status_code=400, detail="No face detected")

    user = db.query(User).filter(User.username == username).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    user.set_embedding(embedding.astype("float32"))
    db.commit()
    return {"status": "success", "message": f"Face enrolled for {username}"}
