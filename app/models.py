from typing import Optional
from datetime import datetime
from sqlmodel import SQLModel, Field


class JobStatus(str):
    APPLIED = "applied"
    SCREEN = "phone_screen"
    ONSITE = "onsite"
    OFFER = "offer"
    REJECTED = "rejected"
    SAVED = "saved"  # not applied yet


class JobBase(SQLModel):
    title: str
    company: str
    location: str
    url: Optional[str] = None
    status: str = JobStatus.SAVED
    priority: int = 3  # 1 = highest, 5 = lowest
    notes: Optional[str] = None


class Job(JobBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)


class JobCreate(JobBase):
    pass


class JobRead(JobBase):
    id: int
    created_at: datetime
    updated_at: datetime


class JobUpdate(SQLModel):
    title: Optional[str] = None
    company: Optional[str] = None
    location: Optional[str] = None
    url: Optional[str] = None
    status: Optional[str] = None
    priority: Optional[int] = None
    notes: Optional[str] = None
