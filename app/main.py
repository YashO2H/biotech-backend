from fastapi import FastAPI
from alembic import command
from alembic.config import Config
from fastapi.middleware.cors import CORSMiddleware
from app.database import SessionLocal
from sqlalchemy import text
import app.repositories.searchRepository as search
import app.repositories.userRepository as user
import app.repositories.authRepository as auth
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000","https://your-netlify-site.netlify.app"],  # frontend origin
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(search.router, prefix="/api")
app.include_router(auth.router, prefix="/auth")
app.include_router(user.router, prefix="/auth")

@app.get("/")
def home():
    return {"message": "API running"}

@app.on_event("startup")
def test_db_connection():
    try:
        db = SessionLocal()
        db.execute(text("SELECT 1"))  # Simple test query
        print("✅ Database connected successfully!")
    except Exception as e:
        print("❌ Failed to connect to database:", e)
    finally:
        db.close()
