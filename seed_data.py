from datetime import datetime

from sqlmodel import Session

from app.database import create_db_and_tables, engine
from app.models import Shift, Worker, WorkerSkill


def seed_data():
    create_db_and_tables()

    with Session(engine) as session:
        worker = Worker(
            name="Raimonds",
            email="raimonds@example.com",
            location="Riga",
        )
        session.add(worker)
        session.commit()
        session.refresh(worker)

        skills = [
            WorkerSkill(worker_id=worker.id, name="warehouse"),
            WorkerSkill(worker_id=worker.id, name="cleaning"),
        ]
        session.add_all(skills)

        shifts = [
            Shift(
                title="Warehouse Assistant",
                company="QuickTask",
                location="Riga",
                start_time=datetime.fromisoformat("2026-07-10T07:00:00"),
                end_time=datetime.fromisoformat("2026-07-10T15:00:00"),
                hourly_rate=8.5,
                required_skill="warehouse",
            ),
            Shift(
                title="Office Cleaner",
                company="CleanPro",
                location="Riga",
                start_time=datetime.fromisoformat("2026-07-11T18:00:00"),
                end_time=datetime.fromisoformat("2026-07-11T22:00:00"),
                hourly_rate=7.5,
                required_skill="cleaning",
            ),
            Shift(
                title="Event Helper",
                company="EventPro",
                location="Riga",
                start_time=datetime.fromisoformat("2026-07-12T12:00:00"),
                end_time=datetime.fromisoformat("2026-07-12T18:00:00"),
                hourly_rate=8.0,
                required_skill="events",
            ),
        ]
        session.add_all(shifts)
        session.commit()

    print("Demo data created.")


if __name__ == "__main__":
    seed_data()