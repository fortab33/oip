# Sprint 2 — Data Foundation Status

## Cel sprintu

Zbudowanie podstawowej warstwy danych dla OIP.

---

## Zrealizowane elementy

### Domain Model

Status: DONE

Dodano definicje:

- Event
- Source
- Observation
- Alert

---

### Database Layer

Status: DONE

Dodano:

- database package
- database connection
- SQLAlchemy engine
- database session
- base model

---

### Event Model

Status: DONE

Utworzono pierwszy model:

Event

Pola:

- id
- event_type
- source
- created_at
- data

---

### Event Service

Status: DONE

Dodano:

- tworzenie Event
- zapis do bazy
- obsługę sesji

---

### Tests

Status: DONE

Dodano:

- test sesji bazy
- test zapisu Event

---

## Aktualny przepływ danych

Collector

↓

Event Service

↓

Database

↓

Event


---

## Następny sprint

Sprint 3 — Collectors

Plan:

- framework collectorów,
- pierwsze źródło danych,
- normalizacja danych,
- zapis obserwacji.
