# OIP Automation Layer

## Cel

Warstwa Automation odpowiada za samodzielne wykonywanie procesów OIP bez ręcznego uruchamiania.

---

## Rola Automation Layer

System automatyzuje:

- uruchamianie collectorów,
- przetwarzanie danych,
- analizę reguł,
- monitorowanie wyników.

---

## Przepływ

Scheduler

↓

Job

↓

Collector

↓

Processing

↓

Intelligence

↓

Monitoring

---

# Scheduler

Scheduler określa:

- kiedy zadanie ma zostać wykonane,
- jak często ma się powtarzać,
- jaki proces uruchomić.

---

# Job

Job jest pojedynczym zadaniem systemowym.

Przykłady:

- pobranie danych,
- analiza obserwacji,
- sprawdzenie alertów.

---

# Monitoring

System zapisuje informacje:

- kiedy zadanie zostało wykonane,
- czy zakończyło się sukcesem,
- ile trwało,
- jakie wystąpiły błędy.

---

# Zasady

## Automatyzacja

Procesy powinny działać bez ręcznej ingerencji.

---

## Historia

Każde wykonanie zadania powinno być możliwe do odtworzenia.

---

## Odporność

Błąd jednego zadania nie powinien zatrzymać całego systemu.

---

# Docelowy przepływ

Timer

↓

Job Runner

↓

Collector

↓

Normalizer

↓

Observation

↓

Rule Engine

↓

Alert
