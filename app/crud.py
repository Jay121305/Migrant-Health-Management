# app/crud.py

from sqlalchemy.orm import Session
from app import models, schemas, utils

# ... existing functions ...

def link_aadhar(db: Session, thuid: str, aadhar: str):
    migrant = db.query(models.Migrant).filter(models.Migrant.thuid == thuid).first()
    if not migrant:
        return None
    migrant.aadhar = aadhar
    db.add(migrant)

    # log action
    audit = models.AuditLog(
        migrant_id=migrant.id,
        action="AADHAR_LINKED",
        details=f"Aadhaar linked: {aadhar}"
    )
    db.add(audit)

    db.commit()
    db.refresh(migrant)
    return migrant

def link_abha(db: Session, thuid: str, abha_id: str):
    migrant = db.query(models.Migrant).filter(models.Migrant.thuid == thuid).first()
    if not migrant:
        return None
    migrant.abha_id = abha_id
    db.add(migrant)

    audit = models.AuditLog(
        migrant_id=migrant.id,
        action="ABHA_LINKED",
        details=f"ABHA ID linked: {abha_id}"
    )
    db.add(audit)

    db.commit()
    db.refresh(migrant)
    return migrant
