from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from .database import engine, SessionLocal
from .models import Base, Observation

import random


Base.metadata.create_all(bind=engine)

app = FastAPI(title="OIP API")


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5173",
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


@app.get("/")
def root():
    return {
        "message": "Open Intelligence Platform API"
    }


@app.get("/status")
def status():
    return {
        "status": "online",
        "alerts": random.randint(0, 6),
        "observations": random.randint(10, 100),
        "users": random.randint(1, 10)
    }


@app.post("/observations")
def create_observation(
    db: Session = Depends(get_db)
):
    observation = Observation(
        type="System Scan",
        status="Recorded"
    )

    db.add(observation)
    db.commit()
    db.refresh(observation)

    return observation


@app.get("/observations")
def get_observations(
    db: Session = Depends(get_db)
):
    return db.query(Observation).all()