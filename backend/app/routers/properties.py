from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import database, crud, schemas

router = APIRouter()

@router.get("/properties", response_model=list[schemas.PropertyOut])
def get_properties(db: Session = Depends(database.SessionLocal)):
    return crud.list_properties(db)
