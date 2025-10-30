# app/ml_model/model_utils.py
import cv2
import numpy as np
from insightface.app import FaceAnalysis

# Initialize the model globally
face_app = FaceAnalysis(providers=['CPUExecutionProvider'])
face_app.prepare(ctx_id=0)

def extract_embedding(image_bytes: bytes) -> np.ndarray | None:
    """Extract face embedding from an uploaded image."""
    nparr = np.frombuffer(image_bytes, np.uint8)
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

    faces = face_app.get(img)
    if not faces:
        return None

    # Get embedding for the first detected face
    return faces[0]['embedding']
