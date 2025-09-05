from app.models.user import User
from app.utils import get_password_hash, verify_password, create_access_token
from sqlalchemy.orm import Session
from fastapi import Depends, HTTPException, APIRouter
from app.database import get_db
from passlib.context import CryptContext
from app.models.auth_request import AuthRequest, LoginRequest


router = APIRouter()
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
ACCESS_TOKEN_EXPIRE_MINUTES = 60


@router.post("/signup")
def signup(request: AuthRequest, db: Session = Depends(get_db)):
    print(request)
    if db.query(User).filter(User.email == request.email).first():
        raise HTTPException(status_code=400, detail="User already registered")

    # Create new user
    user = User(
        email=request.email,
        password=get_password_hash(request.password),
        firstName=request.firstName,
        lastName=request.lastName,
        organization=request.organization,
        role=request.role,
    )
    db.add(user)
    db.commit()
    db.refresh(user)

    token = create_access_token({"id": str(user.id)})
    return {"token": token, "token_type": "bearer"}

@router.post("/login")
def login(request: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == request.email).first()
    if not user or not verify_password(request.password, user.password):
        raise HTTPException(status_code=401, detail="Invalid email or password")

    token = create_access_token({"id": str(user.id)})
    return {"token": token, "token_type": "bearer"}
