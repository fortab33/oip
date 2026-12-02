# Health API

## Endpoint

GET /health

## Cel

Endpoint służy do sprawdzania, czy API działa poprawnie.

Jest wykorzystywany do:

- monitorowania działania systemu,
- sprawdzania dostępności aplikacji,
- testów wdrożenia.

## Request

Metoda:

GET

Ścieżka:

/health

Brak wymaganych parametrów.

## Response

Przykład odpowiedzi:

{
  "status": "ok",
  "project": "OIP",
  "environment": "development"
}

## Pola odpowiedzi

### status

Informuje o stanie API.

Przykład:

ok

---

### project

Nazwa projektu.

Przykład:

OIP

---

### environment

Aktualne środowisko pracy.

Przykład:

development

## Status HTTP

### 200 OK

API działa poprawnie.

### Inne statusy

Pozostałe kody HTTP oznaczają problem z działaniem aplikacji lub infrastruktury.

## Wykorzystanie

Endpoint będzie używany przez:

- system monitoringu,
- automatyczne testy,
- proces wdrażania,
- przyszły dashboard OIP.

## Przyszły rozwój

W kolejnych wersjach endpoint może zostać rozszerzony o:

- wersję API,
- czas działania aplikacji,
- status bazy danych,
- status usług zewnętrznych.
