# OIP Observation Model

## Cel

Observation reprezentuje pojedynczą obserwację danych w systemie OIP.

Jest warstwą pomiędzy surowymi danymi ze źródła a wydarzeniem systemowym.

---

## Rola Observation

Observation opisuje:

- co zostało zaobserwowane,
- skąd pochodzi informacja,
- kiedy została zebrana,
- jaką posiada wartość.

---

## Przykład

Źródło:

DemoCollector

Obserwacja:

field: temperature

value: 21.5

unit: C

time: 12:00

---

# Pola Observation

## id

Unikalny identyfikator obserwacji.

---

## source

Źródło danych.

Przykład:

api_weather

---

## field

Nazwa obserwowanej wartości.

Przykład:

price

---

## value

Wartość obserwacji.

Przykład:

99.99

---

## observed_at

Czas wykonania obserwacji.

---

## metadata

Dodatkowe informacje związane z obserwacją.

Przykłady:

- jednostka,
- lokalizacja,
- parametry źródła.

---

# Relacje

Observation jest powiązane z innymi elementami systemu.

Source

↓

Observation

↓

Event

---

# Zasady modelu

## Historia

Obserwacje nie są nadpisywane.

Każda zmiana danych tworzy nową obserwację.

---

## Normalizacja

Różne źródła danych powinny być przekształcane do wspólnego formatu Observation.

---

## Audyt

Każda obserwacja musi posiadać:

- źródło,
- czas,
- wartość,
- identyfikowalne pochodzenie danych.
