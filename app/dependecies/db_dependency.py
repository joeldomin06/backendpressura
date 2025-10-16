""" Get Session """
from app.database.db import SessionLocal

def get_db():
    """Conexion con la BD

    Yields:
        Session: sesion de la bd
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()