# Shift Board API

A small FastAPI practice project for modelling short-term work shifts, workers, skills, and shift applications.

I built this to practice FastAPI, REST endpoints, validation, SQLModel, and simple backend logic. The idea is loosely inspired by shift/workforce platforms where workers can apply to short-term jobs based on their skills.

![Swagger docs screenshot](screenshots/docs.jpg)

## Features

- Create and list workers
- Add skills to workers
- Create and list shifts
- Filter shifts by skill or location
- Let workers apply to shifts
- Prevent duplicate applications
- Check that a worker has the required skill before applying
- Interactive Swagger docs at `/docs`

## Built With

- FastAPI
- SQLModel
- SQLite
- Uvicorn

## Setup

Clone the project:

```bash
git clone https://github.com/rsilinevich/shift-board-api.git
cd shift-board-api
```

Create a virtual environment and install dependencies:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Run the API:

```bash
uvicorn app.main:app --reload
```

Open:

```text
http://127.0.0.1:8000/docs
```

## Example Requests

### Create a worker

```json
POST /workers

{
  "name": "Raimonds",
  "email": "raimonds@example.com",
  "location": "Riga"
}
```

### Add a skill to a worker

```json
POST /workers/1/skills

{
  "name": "warehouse"
}
```

### Create a shift

```json
POST /shifts

{
  "title": "Warehouse Assistant",
  "company": "QuickTask",
  "location": "Riga",
  "start_time": "2026-07-10T07:00:00",
  "end_time": "2026-07-10T15:00:00",
  "hourly_rate": 8.5,
  "required_skill": "warehouse"
}
```

### Filter shifts

```text
GET /shifts?skill=warehouse
GET /shifts?location=Riga
```

### Apply to a shift

```text
POST /shifts/1/apply?worker_id=1
```

## Notes

This is a small practice API, not a production application. A real version would need authentication, authorization, migrations, tests, better error handling, and deployment configuration.