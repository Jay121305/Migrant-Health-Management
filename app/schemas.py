# app/schemas.py
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class CapsuleOut(BaseModel):
    id: int
    encrypted_data: str

    class Config:
        from_attributes = True  # updated for Pydantic v2


class AuditLogOut(BaseModel):
    id: int
    action: str
    details: Optional[str]
    timestamp: datetime   # ✅ Fix: use datetime not str

    class Config:
        from_attributes = True

class MigrantBase(BaseModel):
    name: str
    age: int
    language: str
    aadhar: Optional[str] = None
    abha_id: Optional[str] = None


class MigrantCreate(BaseModel):
    name: str
    age: int
    language: str
    aadhar: Optional[str] = None
    abha_id: Optional[str] = None


class MigrantOut(BaseModel):
    id: int
    thuid: str   # ✅ Must exist here
    name: str
    age: int
    language: str
    aadhar: Optional[str] = None
    abha_id: Optional[str] = None
    capsules: List[CapsuleOut] = []
    audit_logs: List[AuditLogOut] = []

    class Config:
        from_attributes = True

# ✅ Consent schema (missing one that caused error)
class ConsentIn(BaseModel):
    thuid: str
    doctor_id: str
    fields: Optional[List[str]] = None
    granted: bool = True
