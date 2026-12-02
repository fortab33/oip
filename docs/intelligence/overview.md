# OIP Intelligence Layer

## Cel

Warstwa Intelligence odpowiada za analizę danych i wykrywanie sytuacji wymagających reakcji.

Jej zadaniem jest przekształcenie danych w decyzje.

---

## Rola Intelligence Layer

Warstwa analizuje:

- obserwacje,
- zdarzenia,
- historię danych,
- reguły biznesowe.

---

## Przepływ danych

Observation

↓

Rule Engine

↓

Decision

↓

Alert

---

# Rule Engine

Rule Engine jest silnikiem reguł analitycznych.

Reguła definiuje:

- warunek,
- dane wejściowe,
- wynik.

Przykład:

Jeżeli wartość przekroczy ustalony próg:

utwórz Alert.

---

# Alert

Alert jest wynikiem analizy.

Informuje system lub użytkownika, że wydarzyło się coś istotnego.

Alert zawiera:

- typ,
- poziom ważności,
- powód,
- czas utworzenia,
- dane źródłowe.

---

# Zasady

## Wyjaśnialność

Każda decyzja powinna mieć powód.

System musi wiedzieć:

- dlaczego wykrył problem,
- na podstawie jakich danych,
- jaka reguła została użyta.

---

## Rozszerzalność

Nowe reguły powinny być dodawane bez przebudowy całego systemu.

---

## Historia decyzji

Ważne decyzje powinny być przechowywane i możliwe do odtworzenia.

---

# Przykładowe zastosowania

- wykrycie anomalii,
- zmiana trendu,
- przekroczenie wartości,
- brak danych,
- nietypowe zachowanie źródła.
