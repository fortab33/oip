Open Intelligence Platform (OIP)

«Sports Betting Intelligence Platform»

Open Intelligence Platform (OIP) is an open, modular platform for collecting, processing and analyzing sports betting odds from multiple bookmakers.

The platform continuously monitors odds movements, detects significant market changes, generates trading signals and alerts, and provides historical data for advanced analytics and AI-powered decision support.

---

Vision

The betting market reacts to information faster than traditional news sources.

OIP is designed to observe these market movements, detect anomalies and transform raw bookmaker data into actionable intelligence.

The long-term goal is to build a complete Sports Betting Intelligence Platform capable of monitoring hundreds of competitions, thousands of matches and millions of odds updates every day.

---

Current Features

Data Collection

- Demo Collector
- Modular collector architecture
- Normalized observations

Processing Pipeline

Collector
    ↓
Observation
    ↓
Event
    ↓
Rule Engine
    ↓
Signal
    ↓
Alert Engine
    ↓
Alert

Alert Management

- Alert generation
- Alert acknowledgement
- Alert resolution
- Alert history

Rule Metrics

- Signals generated
- Alerts generated
- Resolved alerts
- Rule performance statistics

REST API

Implemented using FastAPI.

Current endpoints include:

- POST "/observations"
- GET "/observations"
- GET "/events"
- GET "/signals"
- GET "/alerts"
- POST "/alerts/{id}/ack"
- POST "/alerts/{id}/resolve"
- GET "/alerts/{id}/history"
- GET "/metrics/rules"
- POST "/pipeline/run"

---

Project Architecture

Bookmakers
(API / Scrapers)
        │
        ▼
Collectors
        │
        ▼
Normalizer
        │
        ▼
Observations
        │
        ▼
Events
        │
        ▼
Rule Engine
        │
        ├───────────────┐
        ▼               ▼
Signals         Rule Metrics
        │
        ▼
Alert Engine
        │
        ▼
Alerts
        │
        ▼
Alert History

---

Technology Stack

Backend

- Python
- FastAPI
- SQLAlchemy
- SQLite

Planned

- PostgreSQL
- Alembic
- Redis
- Celery
- Docker

---

Roadmap

Version 0.1 (Completed)

- Observation pipeline
- Event processing
- Rule Engine
- Signal generation
- Alert Engine
- Alert History
- Rule Metrics
- REST API

Version 0.2

- React Dashboard
- Charts
- Rule Metrics dashboard
- Alert management interface
- Search & filtering

Version 0.3

- PostgreSQL
- Database migrations
- Authentication
- Role Based Access Control

Version 0.4

- Multiple bookmaker collectors
- Scheduler
- Background workers
- Collector monitoring

Version 0.5

- AI-assisted analysis
- Odds movement prediction
- Arbitrage detection
- Steam move detection
- Trend analysis
- Intelligent recommendations

---

Project Status

Current version:

v0.1

Status:

Backend MVP completed

The core processing pipeline is fully operational and ready for further development.

---

License

License will be added before the first stable release.