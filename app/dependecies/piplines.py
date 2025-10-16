from sqlalchemy.orm import Session
from fastapi import Depends, HTTPException
from app.dependecies.db_dependency import get_db
from app.crud import user_cruds

def get_existing_user(user_id: int, db: Session = Depends(get_db)):
    print(f"dentro del pipeline {user_id}")
    user = user_cruds.get_user_by_id(db, user_id)
    if user is None:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return user
