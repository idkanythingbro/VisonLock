from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import routes_faces, routes_auth

app = FastAPI(title="VisionLock API", version="1.0")

# Allow CORS (for React frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # for dev only; restrict in prod
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
app.include_router(routes_faces.router, prefix="/api/face", tags=["Face Recognition"])
app.include_router(routes_auth.router, prefix="/api/auth", tags=["Auth"])
# app.include_router(routes_users.router, prefix="/api/users", tags=["Users"])

@app.get("/")
def root():
    return {"message": "Welcome to VisionLock API!"}
