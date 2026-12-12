"""
Zbiory: 10 zadań o średniej trudności.

W każdej funkcji zamień `...` na swoje rozwiązanie. Elementy zbiorów, których potrzebujesz, są w `sets_and_dicts.md`.
Sprawdzenie (w głównym folderze projektu):  pytest src/python_2026/dec_12/sets_tasks_medium.py
"""


# --- Zadanie 1 ---

def count_different_vowels(word: str) -> int:
    """
    Ile różnych samogłosek występuje w słowie? Samogłoski to: a, e, i, o, u, y.

    Zakładamy, że słowo składa się z małych liter bez polskich znaków.

    Przykład: 'abrakadabra'  ->  1,  'programowanie'  ->  4   (o, a, i, e)
    """
    ...


def test_count_different_vowels():
    assert count_different_vowels('abrakadabra') == 1
    assert count_different_vowels('programowanie') == 4
    assert count_different_vowels('krtk') == 0
    assert count_different_vowels('aeiouy') == 6
    assert count_different_vowels('') == 0


# --- Zadanie 2 ---

def is_valid_lotto(numbers: list[int]) -> bool:
    """
    Czy kupon lotto jest poprawny? Musi zawierać dokładnie 6 różnych liczb, każda od 1 do 49.

    Przykłady:
        [3, 11, 25, 30, 42, 49]  ->  True
        [3, 11, 25, 30, 42, 3]   ->  False   (3 się powtarza)
        [3, 11, 25, 30, 42, 50]  ->  False   (50 jest za duże)
    """
    ...


def test_is_valid_lotto():
    assert is_valid_lotto([3, 11, 25, 30, 42, 49]) is True
    assert is_valid_lotto([6, 5, 4, 3, 2, 1]) is True
    assert is_valid_lotto([3, 11, 25, 30, 42, 3]) is False
    assert is_valid_lotto([3, 11, 25, 30, 42, 50]) is False
    assert is_valid_lotto([0, 11, 25, 30, 42, 49]) is False
    assert is_valid_lotto([1, 2, 3, 4, 5]) is False
    assert is_valid_lotto([1, 2, 3, 4, 5, 6, 7]) is False
    assert is_valid_lotto([1, 2, 3, 4, 5, 6, 6]) is False


# --- Zadanie 3 ---

def unique_in_order(items: list[str]) -> list[str]:
    """
    Usuń z listy powtórzenia. Zostaw pierwsze wystąpienie każdego elementu i zachowaj kolejność.

    Uwaga: samo `set(items)` nie wystarczy, bo zbiór nie pamięta kolejności.

    Przykład: ['Ola', 'Jan', 'Ola', 'Ewa', 'Jan']  ->  ['Ola', 'Jan', 'Ewa']
    """
    ...


def test_unique_in_order():
    assert unique_in_order(['Ola', 'Jan', 'Ola', 'Ewa', 'Jan']) == ['Ola', 'Jan', 'Ewa']
    assert unique_in_order(['z', 'y', 'x', 'w', 'z', 'v']) == ['z', 'y', 'x', 'w', 'v']
    assert unique_in_order(['a', 'a', 'a']) == ['a']
    assert unique_in_order([]) == []


# --- Zadanie 4 ---

def all_repeated(numbers: list[int]) -> set[int]:
    """
    Zwróć zbiór liczb, które występują na liście więcej niż raz.

    Przykład: [4, 7, 2, 7, 4, 7]  ->  {4, 7}
    """
    ...


def test_all_repeated():
    assert all_repeated([4, 7, 2, 7, 4, 7]) == {4, 7}
    assert all_repeated([1, 2, 3]) == set()
    assert all_repeated([5, 5, 5]) == {5}
    assert all_repeated([]) == set()


# --- Zadanie 5 ---

def missing_numbers(numbers: list[int], n: int) -> list[int]:
    """
    Których liczb od 1 do n (włącznie) brakuje na liście? Zwróć je od najmniejszej do największej.

    Przykład: [5, 1, 3, 3], n = 6  ->  [2, 4, 6]
    """
    ...


def test_missing_numbers():
    assert missing_numbers([5, 1, 3, 3], 6) == [2, 4, 6]
    assert missing_numbers([3, 2, 1], 3) == []
    assert missing_numbers([], 3) == [1, 2, 3]
    assert missing_numbers([100, 2], 3) == [1, 3]


# --- Zadanie 6 ---

def present_every_day(days: list[set[str]]) -> set[str]:
    """
    Każdy element listy to zbiór osób obecnych danego dnia. Zwróć zbiór osób obecnych każdego dnia.

    Zakładamy, że lista zawiera co najmniej jeden dzień.

    Przykład: [{'Ewa', 'Jan', 'Ola'}, {'Jan', 'Ola'}, {'Ola', 'Jan', 'Piotr'}]  ->  {'Jan', 'Ola'}
    """
    ...


def test_present_every_day():
    assert present_every_day([{'Ewa', 'Jan', 'Ola'}, {'Jan', 'Ola'}, {'Ola', 'Jan', 'Piotr'}]) == {'Jan', 'Ola'}
    assert present_every_day([{'Ewa', 'Jan'}]) == {'Ewa', 'Jan'}
    assert present_every_day([{'Ewa'}, {'Jan'}, {'Ewa'}]) == set()
    assert present_every_day([{'Ewa', 'Jan'}, {'Ewa'}, {'Ewa', 'Jan'}]) == {'Ewa'}


# --- Zadanie 7 ---

def has_pair_with_sum(rods: list[int], target: int) -> bool:
    """
    Drewniane pręty inaczej: czy na liście są dwa pręty o łącznej długości `target`?

    Każdego pręta można użyć tylko raz. Rozwiąż jedną pętlą, bez pętli w pętli.

    Podpowiedź: dla każdego pręta zastanów się, jakiej długości brakuje i czy taki pręt już był.

    Przykłady (target = 50):
        [20, 70, 30]  ->  True
        [25, 40]      ->  False   (pręt 25 mamy tylko jeden)
    """
    ...


def test_has_pair_with_sum():
    assert has_pair_with_sum([20, 70, 30], 50) is True
    assert has_pair_with_sum([25, 10, 25], 50) is True
    assert has_pair_with_sum([25, 40], 50) is False
    assert has_pair_with_sum([50, 10], 50) is False
    assert has_pair_with_sum([10, 15, 25], 50) is False
    assert has_pair_with_sum([], 50) is False


# --- Zadanie 8 ---

def count_visited_fields(moves: str) -> int:
    """
    Robot startuje na polu (0, 0) i wykonuje ruchy: 'G' (góra), 'D' (dół), 'L' (lewo), 'P' (prawo).
    Ile różnych pól odwiedził? Pole startowe też się liczy.

    Podpowiedź: elementem zbioru może być para, np. visited.add((x, y)).

    Przykłady:
        'GGP'   ->  4
        'GDGD'  ->  2   (robot chodzi tam i z powrotem)
    """
    ...


def test_count_visited_fields():
    assert count_visited_fields('GGP') == 4
    assert count_visited_fields('GDGD') == 2
    assert count_visited_fields('GPDL') == 4
    assert count_visited_fields('LLLPPPP') == 5
    assert count_visited_fields('') == 1


# --- Zadanie 9 ---

def in_exactly_one_group(groups: list[set[str]]) -> set[str]:
    """
    Mamy listę grup (zbiorów osób). Zwróć zbiór osób, które należą do dokładnie jednej grupy.

    Przykład: [{'Ewa', 'Jan'}, {'Jan', 'Ola'}, {'Jan', 'Piotr'}]  ->  {'Ewa', 'Ola', 'Piotr'}
    """
    ...


def test_in_exactly_one_group():
    assert in_exactly_one_group([{'Ewa', 'Jan'}, {'Jan', 'Ola'}, {'Jan', 'Piotr'}]) == {'Ewa', 'Ola', 'Piotr'}
    assert in_exactly_one_group([{'Ewa'}, {'Ewa'}]) == set()
    assert in_exactly_one_group([{'Ewa'}, {'Ewa'}, {'Ewa'}]) == set()
    assert in_exactly_one_group([{'Ewa', 'Jan'}]) == {'Ewa', 'Jan'}
    assert in_exactly_one_group([]) == set()


# --- Zadanie 10 ---

def new_clients_per_day(days: list[list[str]]) -> list[int]:
    """
    Każdy element listy to lista klientów, którzy danego dnia łączyli się z siecią WiFi.
    Dla każdego dnia policz, ilu klientów pojawiło się po raz pierwszy w historii.

    Uwaga: ten sam klient może połączyć się kilka razy jednego dnia. Liczymy go raz.

    Przykład: [['ewa-iPad', 'jan-XPS', 'ewa-iPad'], ['jan-XPS', 'ola-Dell'], ['ewa-iPad']]  ->  [2, 1, 0]
    """
    ...


def test_new_clients_per_day():
    assert new_clients_per_day([['ewa-iPad', 'jan-XPS', 'ewa-iPad'], ['jan-XPS', 'ola-Dell'], ['ewa-iPad']]) == [2, 1, 0]
    assert new_clients_per_day([['a'], ['b', 'b'], ['a', 'b', 'c']]) == [1, 1, 1]
    assert new_clients_per_day([[], ['a']]) == [0, 1]
    assert new_clients_per_day([]) == []


if __name__ == '__main__':
    test_count_visited_fields()