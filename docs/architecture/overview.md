# OIP Architecture Overview

## 1. Cel systemu

OIP (Operating Intelligence Platform) jest modularną platformą przeznaczoną do zbierania, przetwarzania, analizy i prezentacji danych.

Główne cele systemu:

- gromadzenie danych z wielu źródeł,
- normalizacja danych,
- wykrywanie istotnych zmian,
- generowanie alertów,
- analiza historyczna poprzez replay.

## 2. Ogólna architektura

System składa się z następujących warstw:

Data Sources

↓

Collectors

↓

Normalization

↓

Storage

↓

Detection Engine

↓

Alert Engine

↓

User Interface

## 3. Główne moduły

### Collectors

Odpowiadają za pobieranie danych ze źródeł zewnętrznych.

Przykłady:

- API,
- pliki,
- ręczny import,
- przyszłe integracje.

Cel:

Dostarczyć dane do dalszej analizy.

---

### Normalization Engine

Odpowiada za ujednolicanie danych.

Zadania:

- walidacja danych,
- zmiana różnych formatów na jeden model,
- wykrywanie błędów źródeł.

---

### Storage Layer

Warstwa przechowywania danych.

Przechowuje:

- dane bieżące,
- historię zmian,
- zdarzenia,
- wyniki analiz.

Zasada:

Historia systemu powinna być możliwa do odtworzenia.

---

### Detection Engine

Silnik analizy.

Odpowiada za:

- reguły,
- wykrywanie anomalii,
- scoring,
- przyszłe modele ML.

---

### Alert Engine

Odpowiada za tworzenie alertów.

Każdy alert powinien zawierać:

- powód,
- dane wejściowe,
- czas,
- źródło.

---

### Replay Engine

Moduł umożliwia odtworzenie historii działania systemu.

Pozwala analizować:

- stan danych w przeszłości,
- decyzje systemu,
- historię zdarzeń,
- przyczyny powstania alertów.

Cel:

Ułatwić debugowanie i poprawę jakości systemu.

---

## 4. Zasady architektury

### Modularność

Każdy moduł posiada własną odpowiedzialność i jasno określone zadanie.

Zmiany w jednym module nie powinny wymagać przebudowy całego systemu.

---

### Rozszerzalność

Nowe źródła danych i funkcje powinny być dodawane bez zmiany istniejących elementów.

---

### Wyjaśnialność

System powinien umożliwiać odpowiedź na pytanie:

"Dlaczego została podjęta ta decyzja?"

---

### Historia jako źródło prawdy

Zdarzenia historyczne są przechowywane i mogą być ponownie analizowane.

---

## 5. Aktualny etap

Projekt znajduje się w fazie:

Sprint 1 — Foundation

Aktualne cele:

- przygotowanie repozytorium,
- dokumentacja,
- podstawowa struktura,
- pierwszy backend API.

---

## 6. Przyszły rozwój

Planowane elementy:

- Backend API
- Database Layer
- Collector Framework
- Detection Rules
- Analytics
- Dashboard
- Mobile Interface
- Machine Learning
- AI Assistant
