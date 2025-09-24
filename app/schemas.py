# app/schemas.py
from pydantic import BaseModel
from typing import Optional, List


class CapsuleOut(BaseModel):
    id: int
    encrypted_data: str

    class Config:
        orm_mode = True


class AuditLogOut(BaseModel):
    id: int
    action: str
    details: str
    timestamp: str

    class Config:
        orm_mode = True


class MigrantBase(BaseModel):
    name: str
    age: int
    language: str
    aadhar: Optional[str] = None


class MigrantCreate(MigrantBase):
    pass


class MigrantOut(MigrantBase):
    id: int
    thuid: str
    capsules: List[CapsuleOut] = []
    audit_logs: List[AuditLogOut] = []

    class Config:
        orm_mode = True
