# OIP API Overview

## Cel

API jest warstwą komunikacji pomiędzy systemem OIP a użytkownikami oraz zewnętrznymi aplikacjami.

---

## Rola API

API umożliwia:

- dostęp do danych,
- odczyt obserwacji,
- odczyt alertów,
- sprawdzanie statusu systemu,
- integrację z innymi usługami.

---

## Architektura

Client

↓

API

↓

Services

↓

Database

---

# Struktura API

API powinno posiadać:

- routes,
- schemas,
- dependencies,
- validation.

---

# Główne zasoby

## Observations

Dostęp do danych obserwowanych przez system.

Przykłady:

- lista obserwacji,
- szczegóły obserwacji.

---

## Alerts

Dostęp do wyników analizy.

Przykłady:

- lista alertów,
- szczegóły alertu.

---

## System Status

Informacje o działaniu OIP.

Przykłady:

- stan systemu,
- ostatnie wykonania,
- podstawowe metryki.

---

# Zasady

## Stabilność

Zmiany API nie powinny łamać istniejących integracji.

---

## Walidacja

Każde dane wejściowe powinny być sprawdzane.

---

## Czytelność

Endpointy powinny jasno określać swoje przeznaczenie.

---

# Docelowe endpointy

## Observations

GET /observations

GET /observations/{id}


## Alerts

GET /alerts

GET /alerts/{id}


## Status

GET /status
