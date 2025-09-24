# app/main.py

from fastapi import FastAPI, Depends, HTTPException
from fastapi import FastAPI
from app.database import engine, Base
import app.models  # registers models
Base.metadata.create_all(bind=engine)

app = FastAPI(...)
# ... routes ...

from sqlalchemy.orm import Session
from app import crud, models, schemas, utils
from app.database import SessionLocal, engine
from app.database import engine, Base
import app.models  # ensures models are imported, which registers them with Base
Base.metadata.create_all(bind=engine)


models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Portable Encrypted Health Capsule (PEHC)")


# Dependency: DB Session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Aadhaar linking endpoint
@app.put("/api/migrants/{thuid}/link-aadhar", response_model=schemas.MigrantOut)
def link_aadhar(thuid: str, aadhar: str, db: Session = Depends(get_db)):
    migrant = crud.link_aadhar(db, thuid, aadhar)
    if not migrant:
        raise HTTPException(status_code=404, detail="Migrant not found")
    return migrant


@app.put("/api/migrants/{thuid}/link-abha", response_model=schemas.MigrantOut)
def link_abha(thuid: str, abha_id: str, db: Session = Depends(get_db)):
    migrant = crud.link_abha(db, thuid, abha_id)
    if not migrant:
        raise HTTPException(status_code=404, detail="Migrant not found")
    return migrant
