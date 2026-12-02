# OIP Dashboard Overview

## Cel

Dashboard jest warstwą prezentacji systemu OIP dla operatora.

Jego zadaniem jest pokazanie:

- aktualnego stanu systemu,
- wyników analizy,
- alertów,
- historii działania.

---

## Rola Dashboardu

Dashboard umożliwia:

- obserwację działania OIP,
- szybką reakcję na alerty,
- analizę historii zdarzeń,
- kontrolę automatyzacji.

---

## Architektura

Operator

↓

Dashboard

↓

API

↓

OIP Services

↓

Database

---

# Główne widoki

## System Overview

Pokazuje:

- status systemu,
- aktywne procesy,
- ostatnie wykonania jobów.

---

## Alerts View

Pokazuje:

- listę alertów,
- poziom ważności,
- czas wystąpienia,
- szczegóły zdarzenia.

---

## Observations View

Pokazuje:

- ostatnie obserwacje,
- źródła danych,
- wartości.

---

## Automation View

Pokazuje:

- wykonane zadania,
- status jobów,
- czas działania.

---

# Zasady projektowe

## Czytelność

Najważniejsze informacje powinny być widoczne natychmiast.

---

## Aktualność

Dane powinny pochodzić bezpośrednio z API.

---

## Rozszerzalność

Dashboard powinien pozwalać dodawać kolejne moduły.

---

# Docelowy przepływ

Operator

↓

Dashboard

↓

API

↓

Observations

↓

Alerts

↓

Automation

↓

Monitoring
