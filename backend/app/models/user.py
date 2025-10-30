from sqlalchemy import Column, Integer, String, LargeBinary
from app.core.database import Base
import numpy as np
import json

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    embedding = Column(LargeBinary, nullable=True)  # store serialized embedding

    def set_embedding(self, embedding: np.ndarray):
        """Store numpy array as bytes"""
        self.embedding = embedding.tobytes()

    def get_embedding(self) -> np.ndarray | None:
        """Retrieve numpy array from bytes"""
        if self.embedding:
            return np.frombuffer(self.embedding, dtype=np.float32)
        return None
