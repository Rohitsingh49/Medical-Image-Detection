from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, status
from fastapi.security import HTTPBearer
from sqlalchemy.orm import Session
from datetime import timedelta, datetime
from typing import Optional

from app.schemas import UserCreate, UserLogin, UserResponse, AnalysisResponse
from app.database import get_db
from app.models import User, MedicalHistory
from app.auth import get_password_hash, verify_password, create_access_token, verify_token, get_current_user_from_token, security
from app.ai_service import analyze_medical_image


# ==================== Auth Router ====================
auth_router = APIRouter(prefix="/auth", tags=["authentication"])


@auth_router.post("/register", response_model=UserResponse)
def register(user: UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.email == user.email).first()
    if db_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email already registered")

    hashed_password = get_password_hash(user.password)
    db_user = User(email=user.email, name=user.name, password=hashed_password, provider="email")
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


@auth_router.post("/login")
def login(user: UserLogin, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.email == user.email).first()
    if not db_user or not verify_password(user.password, db_user.password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

    access_token = create_access_token(data={"sub": db_user.email}, expires_delta=timedelta(minutes=60))
    return {"access_token": access_token, "token_type": "bearer", "user": {"id": db_user.id, "email": db_user.email, "name": db_user.name}}


# ==================== Medical Router ====================
medical_router = APIRouter(prefix="/medical", tags=["medical"])


async def get_current_user(token_email: str = Depends(get_current_user_from_token), db: Session = Depends(get_db)) -> User:
    """Dependency to get current user from token and database."""
    user = db.query(User).filter(User.email == token_email).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return user


@medical_router.post("/analyze", response_model=AnalysisResponse)
async def analyze_image(file: UploadFile = File(...), db: Session = Depends(get_db), current_user: User = Depends(get_current_user), credentials = Depends(security)):
    try:
        image_bytes = await file.read()
        analysis = analyze_medical_image(image_bytes)
        medical_record = MedicalHistory(user_id=current_user.id, image_name=file.filename, analysis_result=analysis, created_at=datetime.utcnow())
        db.add(medical_record)
        db.commit()
        db.refresh(medical_record)
        return {"file_name": file.filename, "analysis": analysis, "timestamp": datetime.utcnow(), "id": medical_record.id}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"Analysis failed: {str(e)}")


@medical_router.get("/history")
def get_medical_history(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    history = db.query(MedicalHistory).filter(MedicalHistory.user_id == current_user.id).order_by(MedicalHistory.created_at.desc()).all()
    return {"user_id": current_user.id, "total_records": len(history), "records": [{"id": r.id, "image_name": r.image_name, "analysis_result": (r.analysis_result[:100] + "...") if len(r.analysis_result) > 100 else r.analysis_result, "created_at": r.created_at.isoformat()} for r in history]}


@medical_router.get("/history/{record_id}")
def get_medical_record(record_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    record = db.query(MedicalHistory).filter(MedicalHistory.id == record_id, MedicalHistory.user_id == current_user.id).first()
    if not record:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Record not found")
    return {"id": record.id, "image_name": record.image_name, "analysis_result": record.analysis_result, "created_at": record.created_at.isoformat()}


@medical_router.delete("/history/{record_id}")
def delete_medical_record(record_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    record = db.query(MedicalHistory).filter(MedicalHistory.id == record_id, MedicalHistory.user_id == current_user.id).first()
    if not record:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Record not found")
    db.delete(record)
    db.commit()
    return {"message": "Record deleted successfully"}
