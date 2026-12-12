# Zbiory i słowniki

## Zbiór (`set`)

Kolekcja **bez powtórzeń** i **bez kolejności** (nie ma `s[0]`). Sprawdzenie `x in s` jest bardzo szybkie, nawet dla milionów elementów.

```python
s = {3, 1, 3, 2}         # powtórzona 3 znika
empty = set()            # pusty zbiór (uwaga: {} to pusty słownik!)
t = set([5, 5, 7])       # zbiór z listy: {5, 7}

print(len(s))            # 3
print(2 in s)            # True

s.add(10)                # dodanie (jeśli element już jest, nic się nie zmienia)
s.remove(10)             # usunięcie (błąd KeyError, jeśli elementu nie ma)

for x in s:              # przejście po elementach
    print(x)
```

Działania na dwóch zbiorach:

```python
a = {1, 2, 3}
b = {3, 4}

print(a & b)             # {3}            część wspólna
print(a | b)             # {1, 2, 3, 4}   suma
print(a - b)             # {1, 2}         są w a, nie ma ich w b
```

## Słownik (`dict`)

Przechowuje pary **klucz → wartość**. Klucze się nie powtarzają, a wartość odczytujemy po kluczu, nie po pozycji.

```python
ages = {'Roman': 25, 'Karol': 22}
empty = {}               # pusty słownik

print(ages['Roman'])     # 25   (błąd KeyError, jeśli klucza nie ma)
print(ages.get('Ewa', 0))  # 0  (wartość domyślna, jeśli klucza nie ma)

ages['Ewa'] = 30         # nowy klucz: dodanie
ages['Roman'] = 26       # istniejący klucz: zmiana wartości
del ages['Karol']        # usunięcie

print(len(ages))         # 2
print('Ewa' in ages)     # True (sprawdza klucze, nie wartości)
```

Przechodzenie po słowniku:

```python
for name in ages:                  # same klucze
    print(name)

for name, age in ages.items():     # klucze i wartości
    print(name, age)

print(sum(ages.values()))          # 56, same wartości
```

## Najważniejszy wzorzec: zliczanie

```python
counts = {}
for letter in 'abrakadabra':
    counts[letter] = counts.get(letter, 0) + 1

print(counts)            # {'a': 5, 'b': 2, 'r': 2, 'k': 1, 'd': 1}
```

Zamiast `+ 1` można dodawać dowolną liczbę, np. sumować bajty dla każdej sieci WiFi.

## Co wybrać?

| Potrzebuję | Typ |
|---|---|
| kolejności, powtórzeń, dostępu po pozycji | `list` |
| unikalnych elementów, szybkiego `in` | `set` |
| przypisać coś do czegoś (imię → wiek, sieć → liczba klientów) | `dict` |
