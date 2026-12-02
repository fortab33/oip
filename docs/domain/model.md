# OIP Domain Model

## Cel

Dokument opisuje podstawowe obiekty biznesowe systemu OIP.

Model domeny będzie podstawą dla:

- bazy danych,
- API,
- collectorów,
- analizy danych,
- systemu alertów.

---

# Encje

## Event

Event reprezentuje zdarzenie w systemie.

Przykłady:

- zmiana ceny,
- pojawienie się nowej informacji,
- aktualizacja danych,
- wykrycie anomalii.

Pola:

- id,
- typ zdarzenia,
- czas wystąpienia,
- źródło,
- dane szczegółowe.

---

## Source

Source określa pochodzenie danych.

Przykłady:

- API,
- strona internetowa,
- plik,
- użytkownik.

Pola:

- id,
- nazwa,
- typ,
- konfiguracja,
- status.

---

## Observation

Observation oznacza pojedynczy pomiar lub zaobserwowaną wartość.

Przykład:

Produkt A ma cenę 99 PLN o godzinie 12:00.

Pola:

- id,
- source_id,
- czas obserwacji,
- wartość,
- metadane.

---

## Alert

Alert jest komunikatem wygenerowanym przez system.

Powstaje gdy:

- reguła zostanie spełniona,
- wykryta zostanie anomalia,
- wydarzy się ważna zmiana.

Pola:

- id,
- poziom ważności,
- powód,
- czas utworzenia,
- powiązane dane.

---

# Relacje

Source tworzy Observation.

Observation może prowadzić do Event.

Event może wygenerować Alert.

Schemat:

Source

↓

Observation

↓

Event

↓

Alert

---

# Zasady modelu

## Historia

Ważne zdarzenia nie są usuwane.

System powinien umożliwiać odtworzenie przeszłości.

## Audyt

Każda decyzja powinna mieć:

- źródło,
- czas,
- powód,
- dane wejściowe.

## Rozszerzalność

Nowe typy danych powinny być dodawane bez przebudowy całego systemu.
