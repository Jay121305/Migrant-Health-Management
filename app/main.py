from fastapi import FastAPI, Depends, HTTPException
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
import io
import qrcode

from app import crud, schemas, models
from app.database import SessionLocal, engine, Base

# Create database tables at startup
Base.metadata.create_all(bind=engine)

# ✅ Proper initialization with keyword arguments
app = FastAPI(title="Portable Encrypted Health Capsule (PEHC)")


# --- Dependency for DB session ---
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# --- Root endpoint ---
@app.get("/")
def root():
    return {"message": "PEHC API is running with SQLite"}


# --- Onboard Migrant ---
@app.post("/api/migrants/", response_model=schemas.MigrantOut)
def create_migrant(migrant: schemas.MigrantCreate, db: Session = Depends(get_db)):
    return crud.create_migrant(db=db, migrant=migrant)


# --- Get Migrant by THUID ---
@app.get("/api/migrants/{thuid}", response_model=schemas.MigrantOut)
def get_migrant(thuid: str, db: Session = Depends(get_db)):
    migrant = crud.get_migrant_by_thuid(db=db, thuid=thuid)
    if not migrant:
        raise HTTPException(status_code=404, detail="Migrant not found")
    return migrant


# --- List all Migrants ---
@app.get("/api/migrants/")
def list_migrants(db: Session = Depends(get_db)):
    return crud.get_all_migrants(db=db)


# --- Generate Scannable QR ---
@app.get("/api/qr/{thuid}")
def generate_qr(thuid: str):
    try:
        # Generate QR code that points to migrant detail API
        qr_data = f"http://127.0.0.1:8000/api/migrants/{thuid}"
        qr = qrcode.make(qr_data)

        # Save QR to an in-memory bytes buffer
        buf = io.BytesIO()
        qr.save(buf, format="PNG")
        buf.seek(0)

        # Return actual image stream
        return StreamingResponse(buf, media_type="image/png")

    except Exception as e:
        print("❌ ERROR generating QR:", e)
        return {"error": "Failed to generate QR"}

# --- Consent Management ---
@app.post("/api/consent")
def give_consent(consent: schemas.ConsentIn, db: Session = Depends(get_db)):
    record = crud.store_consent(db, consent)
    return {"ok": True, "consent_id": record.id}


# --- Capsule Fetch (requires consent) ---
@app.get("/api/capsule/{thuid}")
def get_capsule(thuid: str, doctor_id: str, db: Session = Depends(get_db)):
    consent = crud.check_consent(db, thuid, doctor_id)
    if not consent:
        raise HTTPException(status_code=403, detail="Consent not found")

    capsule = crud.get_capsule(db, thuid)
    if not capsule:
        raise HTTPException(status_code=404, detail="Capsule not found")

    return {"thuid": thuid, "capsule": capsule}


# --- Aadhaar Linking ---
@app.put("/api/migrants/{thuid}/link-aadhar", response_model=schemas.MigrantOut)
def link_aadhar(thuid: str, aadhar: str, db: Session = Depends(get_db)):
    migrant = crud.link_aadhar(db, thuid, aadhar)
    if not migrant:
        raise HTTPException(status_code=404, detail="Migrant not found")
    return migrant


# --- ABHA Linking ---
@app.put("/api/migrants/{thuid}/link-abha", response_model=schemas.MigrantOut)
def link_abha(thuid: str, abha_id: str, db: Session = Depends(get_db)):
    migrant = crud.link_abha(db, thuid, abha_id)
    if not migrant:
        raise HTTPException(status_code=404, detail="Migrant not found")
    return migrant


# --- Audit Logs ---
@app.get("/api/audit")
def audit_logs(db: Session = Depends(get_db)):
    return db.query(models.AuditLog).all()
