from contextlib import asynccontextmanager
from typing import Optional

from fastapi import FastAPI, HTTPException, Query
from sqlmodel import Session, select

from app.database import create_db_and_tables, engine
from app.models import (
    Application,
    ApplicationRead,
    Shift,
    ShiftCreate,
    ShiftRead,
    Worker,
    WorkerCreate,
    WorkerRead,
    WorkerSkill,
    WorkerSkillCreate,
    WorkerSkillRead,
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield


app = FastAPI(
    title="Shift Board API",
    description="Small FastAPI project for workers, skills, shifts, and shift applications.",
    version="0.1.0",
    lifespan=lifespan,
)


@app.get("/")
def root():
    return {
        "message": "Shift Board API",
        "docs": "/docs",
    }


@app.post("/workers", response_model=WorkerRead, status_code=201)
def create_worker(worker_data: WorkerCreate):
    with Session(engine) as session:
        existing_worker = session.exec(
            select(Worker).where(Worker.email == worker_data.email)
        ).first()

        if existing_worker:
            raise HTTPException(status_code=400, detail="Worker with this email already exists.")

        worker = Worker.model_validate(worker_data)
        session.add(worker)
        session.commit()
        session.refresh(worker)

        return worker


@app.get("/workers", response_model=list[WorkerRead])
def list_workers():
    with Session(engine) as session:
        return session.exec(select(Worker)).all()


@app.get("/workers/{worker_id}", response_model=WorkerRead)
def get_worker(worker_id: int):
    with Session(engine) as session:
        worker = session.get(Worker, worker_id)

        if not worker:
            raise HTTPException(status_code=404, detail="Worker not found.")

        return worker


@app.post("/workers/{worker_id}/skills", response_model=WorkerSkillRead, status_code=201)
def add_worker_skill(worker_id: int, skill_data: WorkerSkillCreate):
    with Session(engine) as session:
        worker = session.get(Worker, worker_id)

        if not worker:
            raise HTTPException(status_code=404, detail="Worker not found.")

        existing_skill = session.exec(
            select(WorkerSkill).where(
                WorkerSkill.worker_id == worker_id,
                WorkerSkill.name == skill_data.name,
            )
        ).first()

        if existing_skill:
            raise HTTPException(status_code=400, detail="Worker already has this skill.")

        skill = WorkerSkill(worker_id=worker_id, name=skill_data.name)
        session.add(skill)
        session.commit()
        session.refresh(skill)

        return skill


@app.get("/workers/{worker_id}/skills", response_model=list[WorkerSkillRead])
def list_worker_skills(worker_id: int):
    with Session(engine) as session:
        worker = session.get(Worker, worker_id)

        if not worker:
            raise HTTPException(status_code=404, detail="Worker not found.")

        return session.exec(
            select(WorkerSkill).where(WorkerSkill.worker_id == worker_id)
        ).all()


@app.post("/shifts", response_model=ShiftRead, status_code=201)
def create_shift(shift_data: ShiftCreate):
    if shift_data.end_time <= shift_data.start_time:
        raise HTTPException(status_code=400, detail="Shift end time must be after start time.")

    if shift_data.hourly_rate <= 0:
        raise HTTPException(status_code=400, detail="Hourly rate must be positive.")

    with Session(engine) as session:
        shift = Shift.model_validate(shift_data)
        session.add(shift)
        session.commit()
        session.refresh(shift)

        return shift


@app.get("/shifts", response_model=list[ShiftRead])
def list_shifts(
    skill: Optional[str] = Query(default=None),
    location: Optional[str] = Query(default=None),
):
    with Session(engine) as session:
        statement = select(Shift)

        if skill:
            statement = statement.where(Shift.required_skill == skill)

        if location:
            statement = statement.where(Shift.location == location)

        return session.exec(statement).all()


@app.get("/shifts/{shift_id}", response_model=ShiftRead)
def get_shift(shift_id: int):
    with Session(engine) as session:
        shift = session.get(Shift, shift_id)

        if not shift:
            raise HTTPException(status_code=404, detail="Shift not found.")

        return shift


@app.post("/shifts/{shift_id}/apply", response_model=ApplicationRead, status_code=201)
def apply_to_shift(shift_id: int, worker_id: int):
    with Session(engine) as session:
        worker = session.get(Worker, worker_id)

        if not worker:
            raise HTTPException(status_code=404, detail="Worker not found.")

        shift = session.get(Shift, shift_id)

        if not shift:
            raise HTTPException(status_code=404, detail="Shift not found.")

        existing_application = session.exec(
            select(Application).where(
                Application.worker_id == worker_id,
                Application.shift_id == shift_id,
            )
        ).first()

        if existing_application:
            raise HTTPException(status_code=400, detail="Worker already applied to this shift.")

        worker_skills = session.exec(
            select(WorkerSkill).where(WorkerSkill.worker_id == worker_id)
        ).all()

        worker_skill_names = {skill.name.lower() for skill in worker_skills}

        if shift.required_skill.lower() not in worker_skill_names:
            raise HTTPException(
                status_code=400,
                detail=f"Worker does not have required skill: {shift.required_skill}",
            )

        application = Application(
            worker_id=worker_id,
            shift_id=shift_id,
            status="pending",
        )

        session.add(application)
        session.commit()
        session.refresh(application)

        return application


@app.get("/workers/{worker_id}/applications", response_model=list[ApplicationRead])
def list_worker_applications(worker_id: int):
    with Session(engine) as session:
        worker = session.get(Worker, worker_id)

        if not worker:
            raise HTTPException(status_code=404, detail="Worker not found.")

        return session.exec(
            select(Application).where(Application.worker_id == worker_id)
        ).all()