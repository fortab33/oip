from random import randint
from contextlib import asynccontextmanager
import threading

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .database import engine, Base
from . import models

from .scheduler.runner import run_scheduler

from .api.routers import (
    alerts,
    bookmakers,
    events,
    history,
    leagues,
    matches,
    metrics,
    observations,
    pipeline,
    providers,
    quota,
    signals,
    sports,
)

from .api.routers import chart

Base.metadata.create_all(
    bind=engine,
)


@asynccontextmanager
async def lifespan(app: FastAPI):

    print("[LIFESPAN] starting scheduler")

    scheduler_thread = threading.Thread(
        target=run_scheduler,
        daemon=True,
    )

    scheduler_thread.start()

    print("[LIFESPAN] scheduler started")

    yield


app = FastAPI(
    title="OIP API",
    version="1.0.0",
    lifespan=lifespan,
)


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


@app.get("/")
def root():
    return {
        "message": "Open Intelligence Platform API",
        "version": "1.0.0",
    }


@app.get("/status")
def status():
    return {
        "status": "online",
        "alerts": randint(0, 6),
        "observations": randint(10, 100),
        "users": randint(1, 10),
    }


app.include_router(observations.router)
app.include_router(events.router)
app.include_router(signals.router)
app.include_router(alerts.router)
app.include_router(metrics.router)
app.include_router(bookmakers.router)
app.include_router(pipeline.router)
app.include_router(sports.router)
app.include_router(leagues.router)
app.include_router(matches.router)
app.include_router(providers.router)
app.include_router(quota.router)
app.include_router(history.router)
app.include_router(chart.router)