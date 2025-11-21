from sqlalchemy.orm import Session
from . import models, schemas, auth

def create_user(db: Session, user: schemas.UserCreate):
    hashed = auth.get_password_hash(user.password)
    db_user = models.User(email=user.email, hashed_password=hashed)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()

def list_properties(db: Session):
    return db.query(models.Property).all()

def create_investment(db: Session, user_id: int, investment: schemas.InvestmentCreate):
    db_inv = models.Investment(user_id=user_id, **investment.dict())
    db.add(db_inv)
    db.commit()
    db.refresh(db_inv)
    return db_inv
