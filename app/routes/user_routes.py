from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.dependecies import piplines
from app.dependecies.db_dependency import get_db
import app.schemas.user_schemas as schemas
from app.crud import user_cruds as crud
from app.models import models

router = APIRouter()

@router.get("/",response_model=list[schemas.UserRead])
def get_all_users(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_users(db,skip,limit)

@router.get("/{user_id}",response_model=schemas.UserRead)
def get_user_by_id(user_id: int, db: Session = Depends(get_db)):
    user = crud.get_user_by_id(db,user_id)
    if user is None:
        raise HTTPException(status_code=400, detail=f"No se ha encontrado el usuario de id={id}")
    return user

@router.post("/",response_model=schemas.UserRead)
def create_user(user_info: schemas.CreateUser, db: Session = Depends(get_db)):
    user = crud.get_user_by_mail(db,user_info.mail)
    if user:
        raise HTTPException(status_code=400, 
                            detail=f"Ya existe un usuario con el correo {user_info.mail}")
    return crud.create_user(db,user_info)

@router.patch("/{user_id}",response_model=schemas.UserRead)
def update_user(
    user_info: schemas.UpdateUser,
    db: Session = Depends(get_db),
    user: models.User = Depends(piplines.get_existing_user)
    ):
    return crud.update_user(db,user,user_info)

@router.delete("/{user_id}",response_model=schemas.UserRead)
def delete_user(
    full: bool = False,
    db: Session = Depends(get_db), 
    user: models.User = Depends(piplines.get_existing_user)
    ):
    return crud.delete_user(db,user,full)
