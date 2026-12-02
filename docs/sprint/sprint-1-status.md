# Sprint 1 — Foundation Status

## Cel sprintu

Przygotowanie podstaw projektu OIP.

## Zrealizowane elementy

### Repository

Status: DONE

- utworzone repozytorium
- podstawowa struktura katalogów
- dokumentacja projektu

---

### Backend API

Status: DONE

Utworzono:

- FastAPI application
- konfigurację aplikacji
- routing
- endpoint health

---

### Testing

Status: DONE

Dodano:

- pytest
- pierwszy test API
- konfigurację testów

---

### Documentation

Status: DONE

Dodano:

- architekturę systemu
- roadmapę
- dokumentację endpointu health

---

## Aktualny endpoint

GET /health

Przykładowa odpowiedź:

{
  "status": "ok",
  "project": "OIP",
  "environment": "development"
}

---

## Następny sprint

Sprint 2 — Data Foundation

Plan:

- modele danych
- baza danych
- migracje
- pierwsze encje domenowe
