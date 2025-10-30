import numpy as np
from fastapi import HTTPException
from app.ml_model.model_utils import extract_embedding
from app.models.user import User
from sqlalchemy.orm import Session

def verify_face(file_bytes: bytes, db: Session, username: str):
    user = db.query(User).filter(User.username == username).first()
    if not user or user.embedding is None:
        raise HTTPException(status_code=400, detail="User has no enrolled face")

    stored_embedding = user.get_embedding()
    test_embedding = extract_embedding(file_bytes)
    if test_embedding is None:
        raise HTTPException(status_code=400, detail="No face detected")

    # Compute cosine similarity
    cos_sim = float((np.dot(stored_embedding, test_embedding) / (
        np.linalg.norm(stored_embedding) * np.linalg.norm(test_embedding)))
    )

    verified = bool(cos_sim > 0.5)  # adjust threshold if needed
    return {
        "verified": verified,
        "similarity": (cos_sim)
    }
