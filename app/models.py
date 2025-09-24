# app/models.py
from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Text
from sqlalchemy.orm import relationship
from datetime import datetime

from app.database import Base

class Migrant(Base):
    __tablename__ = "migrants"

    id = Column(Integer, primary_key=True, index=True)
    thuid = Column(String, unique=True, index=True, nullable=False)
    name = Column(String, index=True, nullable=False)
    age = Column(Integer, nullable=False)
    language = Column(String, nullable=False)
    aadhar = Column(String, unique=True, index=True, nullable=True)
    abha_id = Column(String, unique=True, index=True, nullable=True)

    capsules = relationship("Capsule", back_populates="migrant")
    audit_logs = relationship("AuditLog", back_populates="migrant")


class Capsule(Base):
    __tablename__ = "capsules"

    id = Column(Integer, primary_key=True, index=True)
    migrant_id = Column(Integer, ForeignKey("migrants.id"), nullable=False)
    encrypted_data = Column(Text, nullable=False)

    migrant = relationship("Migrant", back_populates="capsules")


class Consent(Base):
    __tablename__ = "consents"

    id = Column(Integer, primary_key=True, index=True)
    thuid = Column(String, nullable=False, index=True)
    doctor_id = Column(String, nullable=False)
    fields = Column(Text, nullable=True)
    granted = Column(Integer, default=1)  # 1 for True / 0 for False


class AuditLog(Base):
    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True, index=True)
    migrant_id = Column(Integer, ForeignKey("migrants.id"), nullable=True)
    action = Column(String, nullable=False)
    details = Column(Text, nullable=True)
    timestamp = Column(DateTime, default=datetime.utcnow)

    migrant = relationship("Migrant", back_populates="audit_logs")
