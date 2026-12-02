# Sprint 3 — Collectors Status

## Cel sprintu

Zbudowanie podstawowego systemu pozyskiwania danych dla OIP.

---

## Zrealizowane elementy

### Collector Framework

Status: DONE

Dodano:

- bazową klasę CollectorBase,
- standard działania collectorów,
- strukturę pakietu collectors.

---

### Collector Registry

Status: DONE

Dodano:

- rejestr collectorów,
- możliwość zarządzania dostępnymi źródłami.

---

### Demo Collector

Status: DONE

Utworzono pierwszy collector:

DemoCollector

Funkcja:

- generowanie przykładowych danych,
- przygotowanie danych do dalszego przetwarzania.

---

### Collector Pipeline

Status: DONE

Dodano przepływ:

Collector

↓

Event Service

↓

Database

---

### Tests

Status: DONE

Dodano test:

- pełny przepływ collectora,
- zapis Event do bazy.

---

## Aktualna architektura

Source

↓

Collector

↓

Event Service

↓

Database

↓

Event

---

## Następny sprint

Sprint 4 — Data Processing

Plan:

- Observation model,
- normalizacja danych,
- walidacja,
- przygotowanie analizy.
