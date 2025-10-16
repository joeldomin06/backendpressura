"""App User Cruds"""
from sqlalchemy.orm import Session

from app.models import models
from app.schemas import user_schemas as schemas
from app.core.security import get_password_hash, verify_password

def get_users(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.User).offset(skip).limit(limit).all()

def get_user_by_id(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()

def get_user_by_mail(db: Session, user_mail: str):
    return db.query(models.User).filter(models.User.mail == user_mail).first()

def create_user(db: Session, user: schemas.CreateUser):
    hashed = get_password_hash(user.password)
    db_user = models.User(
        name=user.name,
        mail=user.mail,
        password=hashed,
        is_active=user.is_active
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def authenticate_user(db: Session, mail: str, password: str):
    user = get_user_by_mail(db, mail)
    if not user:
        return None
    if not verify_password(password, user.password):
        return None
    return user

def update_user(db: Session, db_user: models.User, user: schemas.UpdateUser):
    update_data = user.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_user, key, value)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def delete_user(db: Session, db_user: models.User, full: bool):
    if full:
        db.delete(db_user)
        db.commit()
    else:
        db_user.is_active = False
        db.commit()
        db.refresh(db_user)
    return db_user
