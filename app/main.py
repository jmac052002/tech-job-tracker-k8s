from typing import List, Optional

import os
from datetime import datetime

from fastapi import FastAPI, HTTPException, Depends, Query
from sqlmodel import SQLModel, Session, create_engine, select

from .models import Job, JobCreate, JobRead, JobUpdate

# --- Database setup ---
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./jobs.db")

# For SQLite, check_same_thread=False is needed for multi-threaded access.
connect_args = {}
if DATABASE_URL.startswith("sqlite"):
    connect_args = {"check_same_thread": False}

engine = create_engine(DATABASE_URL, echo=False, connect_args=connect_args)


def create_db_and_tables():
    SQLModel.metadata.create_all(engine)


def get_session():
    with Session(engine) as session:
        yield session


# --- FastAPI app ---
app = FastAPI(
    title="Tech Job Tracker API",
    version="0.1.0",
    description="Track job applications (local + remote) with statuses and notes.",
)


@app.on_event("startup")
def on_startup():
    create_db_and_tables()


@app.get("/health", tags=["health"])
def health_check():
    return {"status": "ok"}


@app.post("/jobs", response_model=JobRead, tags=["jobs"])
def create_job(job_in: JobCreate, session: Session = Depends(get_session)):
    job = Job.from_orm(job_in)
    session.add(job)
    session.commit()
    session.refresh(job)
    return job


@app.get("/jobs", response_model=List[JobRead], tags=["jobs"])
def list_jobs(
    status: Optional[str] = Query(default=None),
    priority: Optional[int] = Query(default=None),
    session: Session = Depends(get_session),
):
    statement = select(Job)
    if status:
        statement = statement.where(Job.status == status)
    if priority:
        statement = statement.where(Job.priority == priority)

    jobs = session.exec(statement).all()
    return jobs


@app.get("/jobs/{job_id}", response_model=JobRead, tags=["jobs"])
def get_job(job_id: int, session: Session = Depends(get_session)):
    job = session.get(Job, job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return job


@app.patch("/jobs/{job_id}", response_model=JobRead, tags=["jobs"])
def update_job(
    job_id: int, job_update: JobUpdate, session: Session = Depends(get_session)
):
    job = session.get(Job, job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    job_data = job_update.dict(exclude_unset=True)
    for key, value in job_data.items():
        setattr(job, key, value)

    job.updated_at = datetime.utcnow()
    session.add(job)
    session.commit()
    session.refresh(job)
    return job


@app.delete("/jobs/{job_id}", tags=["jobs"])
def delete_job(job_id: int, session: Session = Depends(get_session)):
    job = session.get(Job, job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    session.delete(job)
    session.commit()
    return {"ok": True}
