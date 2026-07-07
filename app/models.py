from datetime import datetime
from typing import Optional

from sqlmodel import Field, SQLModel

class WorkerBase(SQLModel):
    name: str
    email: str
    location: str

class Worker(WorkerBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)

class WorkerCreate(WorkerBase):
    pass

class WorkerRead(WorkerBase):
    id: int

class WorkerSkillBase(SQLModel):
    name: str

class WorkerSkill(WorkerSkillBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    worker_id: int = Field(foreign_key="worker.id")

class WorkerSkillCreate(WorkerSkillBase):
    pass

class WorkerSkillRead(WorkerSkillBase):
    id: int
    worker_id: int

class ShiftBase(SQLModel):
    title: str
    company: str
    location: str
    start_time: datetime
    end_time: datetime
    hourly_rate: float
    required_skill: str

class Shift(ShiftBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)

class ShiftCreate(ShiftBase):
    pass

class ShiftRead(ShiftBase):
    id: int

class ApplicationBase(SQLModel):
    worker_id: int
    shift_id: int
    status: str = "pending"

class Application(ApplicationBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)

class ApplicationRead(ApplicationBase):
    id: int
    created_at: datetime