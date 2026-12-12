"""
Słowniki: 10 zadań o średniej trudności.

W każdej funkcji zamień `...` na swoje rozwiązanie. Elementy słowników, których potrzebujesz, są w `sets_and_dicts.md`.
Sprawdzenie (w głównym folderze projektu):  pytest src/python_2026/dec_12/dicts_tasks_medium.py
"""


# --- Zadanie 1 ---

def invert_phone_book(phone_book: dict[str, int]) -> dict[int, str]:
    """
    Książka telefoniczna zawiera pary imię -> numer. Zwróć nowy słownik z parami numer -> imię.

    Zakładamy, że numery się nie powtarzają.

    Przykład: {'Ewa': 111, 'Jan': 222}  ->  {111: 'Ewa', 222: 'Jan'}
    """
    ...


def test_invert_phone_book():
    assert invert_phone_book({'Ewa': 111, 'Jan': 222}) == {111: 'Ewa', 222: 'Jan'}
    assert invert_phone_book({'Ola': 5}) == {5: 'Ola'}
    assert invert_phone_book({}) == {}


# --- Zadanie 2 ---

def first_unique_letter(text: str) -> str:
    """
    Zwróć pierwszą literę, która występuje w tekście dokładnie raz. Jeśli takiej nie ma, zwróć ''.

    Przykłady:
        'abrakadabra'  ->  'k'   (k i d występują raz, ale k jest wcześniej)
        'abab'         ->  ''
    """
    ...


def test_first_unique_letter():
    assert first_unique_letter('abrakadabra') == 'k'
    assert first_unique_letter('abab') == ''
    assert first_unique_letter('kot') == 'k'
    assert first_unique_letter('aab') == 'b'
    assert first_unique_letter('') == ''


# --- Zadanie 3 ---

def merge_stocks(stock_a: dict[str, int], stock_b: dict[str, int]) -> dict[str, int]:
    """
    Dwa magazyny przechowują pary produkt -> liczba sztuk. Zwróć nowy słownik z łączną liczbą sztuk.

    Uwaga: nie zmieniaj przekazanych słowników.

    Przykład: {'kawa': 5, 'herbata': 2} i {'kawa': 1, 'cukier': 7}  ->  {'kawa': 6, 'herbata': 2, 'cukier': 7}
    """
    ...


def test_merge_stocks():
    a = {'kawa': 5, 'herbata': 2}
    b = {'kawa': 1, 'cukier': 7}
    assert merge_stocks(a, b) == {'kawa': 6, 'herbata': 2, 'cukier': 7}
    assert a == {'kawa': 5, 'herbata': 2}  # bez zmian
    assert b == {'kawa': 1, 'cukier': 7}  # bez zmian
    assert merge_stocks({}, {'kawa': 1}) == {'kawa': 1}
    assert merge_stocks({}, {}) == {}


# --- Zadanie 4 ---

def can_write_word(word: str, letters: str) -> bool:
    """
    Mamy klocki z literami. Czy da się z nich ułożyć słowo? Każdego klocka można użyć tylko raz.

    Przykłady:
        'kot', 'otwk'   ->  True
        'mama', 'amxm'  ->  False   (brakuje drugiego a)
    """
    ...


def test_can_write_word():
    assert can_write_word('kot', 'otwk') is True
    assert can_write_word('mama', 'amxm') is False
    assert can_write_word('mama', 'aamm') is True
    assert can_write_word('kot', 'kt') is False
    assert can_write_word('', 'abc') is True


# --- Zadanie 5 ---

def average_grades(grades: dict[str, list[int]]) -> dict[str, float]:
    """
    Słownik zawiera pary imię -> lista ocen. Zwróć słownik z parami imię -> średnia ocen.

    Osoby bez ocen pomiń.

    Przykład: {'Ewa': [5, 4], 'Jan': [3], 'Ola': []}  ->  {'Ewa': 4.5, 'Jan': 3.0}
    """
    ...


def test_average_grades():
    assert average_grades({'Ewa': [5, 4], 'Jan': [3], 'Ola': []}) == {'Ewa': 4.5, 'Jan': 3.0}
    assert average_grades({'Ewa': [2, 3, 4, 5]}) == {'Ewa': 3.5}
    assert average_grades({'Ola': []}) == {}
    assert average_grades({}) == {}


# --- Zadanie 6 ---

def group_by_length(words: list[str]) -> dict[int, list[str]]:
    """
    Pogrupuj słowa według długości. Kluczem jest długość, a wartością lista słów tej długości.

    W każdej grupie zachowaj kolejność z listy.

    Podpowiedź: jeśli klucza jeszcze nie ma w słowniku, zacznij od pustej listy.

    Przykład: ['kot', 'mama', 'pies', 'lis']  ->  {3: ['kot', 'lis'], 4: ['mama', 'pies']}
    """
    ...


def test_group_by_length():
    assert group_by_length(['kot', 'mama', 'pies', 'lis']) == {3: ['kot', 'lis'], 4: ['mama', 'pies']}
    assert group_by_length(['a', 'a']) == {1: ['a', 'a']}
    assert group_by_length([]) == {}


# --- Zadanie 7 ---

def sell(stock: dict[str, int], sold: list[str]) -> None:
    """
    Sklep sprzedał produkty z listy `sold` (każdy wpis to jedna sztuka). Zaktualizuj stan magazynu.
    Jeśli liczba sztuk spadnie do 0, usuń produkt ze słownika.

    Uwaga: funkcja ma zmienić przekazany słownik i niczego nie zwracać.
    Zakładamy, że towaru wystarczy dla każdej sprzedaży.

    Przykład: {'kawa': 3, 'cukier': 1} i ['kawa', 'cukier', 'kawa']  ->  słownik zmienia się na {'kawa': 1}
    """
    ...


def test_sell():
    stock = {'kawa': 3, 'cukier': 1}
    sell(stock, ['kawa', 'cukier', 'kawa'])
    assert stock == {'kawa': 1}
    sell(stock, [])
    assert stock == {'kawa': 1}
    sell(stock, ['kawa'])
    assert stock == {}


# --- Zadanie 8 ---

def election_winners(votes: list[str]) -> list[str]:
    """
    Kto dostał najwięcej głosów? Jeśli jest remis, zwróć wszystkie osoby z najlepszym wynikiem.

    Zwróć listę imion w kolejności alfabetycznej.

    Przykłady:
        ['Jan', 'Ewa', 'Jan']                ->  ['Jan']
        ['Jan', 'Ewa', 'Jan', 'Ewa', 'Ola']  ->  ['Ewa', 'Jan']
    """
    ...


def test_election_winners():
    assert election_winners(['Jan', 'Ewa', 'Jan']) == ['Jan']
    assert election_winners(['Jan', 'Ewa', 'Jan', 'Ewa', 'Ola']) == ['Ewa', 'Jan']
    assert election_winners(['Ola', 'Jan', 'Ewa']) == ['Ewa', 'Jan', 'Ola']
    assert election_winners([]) == []


# --- Zadanie 9 ---

def roman_to_int(roman: str) -> int:
    """
    Zamień liczbę rzymską na zwykłą. Wartości: I = 1, V = 5, X = 10, L = 50, C = 100, D = 500, M = 1000.

    Zasada: wartości dodajemy, ale jeśli po znaku stoi znak o większej wartości, to ten pierwszy odejmujemy.
    Zakładamy, że zapis jest poprawny.

    Podpowiedź: wartości znaków trzymaj w słowniku.

    Przykłady:
        'XVI'  ->  16   (10 + 5 + 1)
        'XIV'  ->  14   (10 - 1 + 5)
    """
    ...


def test_roman_to_int():
    assert roman_to_int('XVI') == 16
    assert roman_to_int('XIV') == 14
    assert roman_to_int('III') == 3
    assert roman_to_int('IX') == 9
    assert roman_to_int('MCMXCIV') == 1994
    assert roman_to_int('MMXXVI') == 2026


# --- Zadanie 10 ---

def unique_clients_per_network(connections: list[tuple[str, str]]) -> dict[str, int]:
    """
    Każdy element listy to para: (nazwa sieci WiFi, nazwa klienta).
    Policz, ilu różnych klientów łączyło się z każdą siecią.

    Podpowiedź: wartością w słowniku może być zbiór. Najpierw zbierz klientów, a potem ich policz.

    Przykład: [('eduroam', 'ewa-iPad'), ('eduroam', 'jan-XPS'), ('eduroam', 'ewa-iPad'), ('Dorm-Net', 'ewa-iPad')]
        ->  {'eduroam': 2, 'Dorm-Net': 1}
    """
    ...


def test_unique_clients_per_network():
    connections = [('eduroam', 'ewa-iPad'), ('eduroam', 'jan-XPS'), ('eduroam', 'ewa-iPad'), ('Dorm-Net', 'ewa-iPad')]
    assert unique_clients_per_network(connections) == {'eduroam': 2, 'Dorm-Net': 1}
    assert unique_clients_per_network([('eduroam', 'a'), ('eduroam', 'a')]) == {'eduroam': 1}
    assert unique_clients_per_network([]) == {}
