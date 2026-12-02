# OIP Collectors Overview

## Cel

Collectors są modułami odpowiedzialnymi za pobieranie danych z zewnętrznych źródeł.

Collector pobiera dane, przygotowuje je i przekazuje dalej do systemu OIP.

---

## Przepływ danych

Źródło danych

↓

Collector

↓

Normalization

↓

Event Service

↓

Database

---

## Zadania collectora

Collector odpowiada za:

- komunikację ze źródłem danych,
- pobranie informacji,
- podstawową walidację,
- przekazanie danych do dalszego przetwarzania.

---

## Rodzaje źródeł

Przykłady:

- API,
- strony internetowe,
- pliki,
- bazy danych,
- ręczny import.

---

## Standard collectora

Każdy collector powinien posiadać:

- nazwę,
- identyfikator,
- konfigurację,
- metodę pobierania danych,
- obsługę błędów.

---

## Podstawowy cykl działania

1. Uruchomienie collectora.

2. Połączenie ze źródłem.

3. Pobranie danych.

4. Normalizacja danych.

5. Przekazanie do systemu.

6. Zapis wyniku.

---

## Zasady

### Niezależność

Collector nie powinien znać szczegółów bazy danych.

---

### Rozszerzalność

Nowe źródło danych powinno wymagać dodania nowego collectora, a nie zmiany całego systemu.

---

### Historia

Każde pobranie danych powinno być możliwe do prześledzenia.
