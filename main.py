from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

import models
import schemas

from database import engine, Base, SessionLocal

app = FastAPI()

Base.metadata.create_all(bind=engine)

# Database dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def home():
    return {"message": "Job Portal API Running"}


@app.post("/register")
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):

    existing_user = db.query(models.User).filter(
        models.User.email == user.email
    ).first()

    if existing_user:
        return {"message": "Email already registered"}

    new_user = models.User(
        name=user.name,
        email=user.email,
        password=user.password
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {"message": "User registered successfully"}


@app.post("/login")
def login(user: schemas.UserLogin, db: Session = Depends(get_db)):

    found_user = db.query(models.User).filter(
        models.User.email == user.email
    ).first()

    if not found_user:
        return {"message": "User not found"}

    if found_user.password != user.password:
        return {"message": "Invalid password"}

    return {"message": "Login successful"}
@app.post("/jobs")
def create_job(job: schemas.JobCreate, db: Session = Depends(get_db)):
    new_job = models.Job(
        title=job.title,
        company=job.company,
        location=job.location,
        salary=job.salary
    )
    db.add(new_job)
    db.commit()
    db.refresh(new_job)

    return {"message": "Job created successfully"}


@app.get("/jobs")
def get_jobs(db: Session = Depends(get_db)):
    jobs = db.query(models.Job).all()
    return jobs
@app.get("/jobs/{job_id}")
def get_single_job(job_id: int, db: Session = Depends(get_db)):
    job = db.query(models.Job).filter(models.Job.id == job_id).first()

    if not job:
        return {"message": "Job not found"}

    return job


@app.put("/jobs/{job_id}")
def update_job(job_id: int, job: schemas.JobCreate, db: Session = Depends(get_db)):
    found_job = db.query(models.Job).filter(models.Job.id == job_id).first()

    if not found_job:
        return {"message": "Job not found"}

    found_job.title = job.title
    found_job.company = job.company
    found_job.location = job.location
    found_job.salary = job.salary

    db.commit()
    return {"message": "Job updated successfully"}


@app.delete("/jobs/{job_id}")
def delete_job(job_id: int, db: Session = Depends(get_db)):
    found_job = db.query(models.Job).filter(models.Job.id == job_id).first()

    if not found_job:
        return {"message": "Job not found"}

    db.delete(found_job)
    db.commit()

    return {"message": "Job deleted successfully"}