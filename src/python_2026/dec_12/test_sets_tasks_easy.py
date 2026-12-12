"""
Zbiory: 6 prostych zadań.

W każdej funkcji zamień `...` na swoje rozwiązanie. Wszystko, czego potrzebujesz, jest w `sets_and_dicts.md`.
Sprawdzenie (w głównym folderze projektu):  pytest src/python_2026/dec_12/test_sets_tasks_easy.py
"""


# --- Zadanie 1 ---

def count_unique(numbers: list[int]) -> int:
    """
    Ile różnych liczb jest na liście?

    Przykład: [5, 3, 5, 5, 1]  ->  3   (5, 3 i 1)
    """
    return len(set(numbers))


def test_count_unique():
    assert count_unique([5, 3, 5, 5, 1]) == 3
    assert count_unique([7, 7, 7]) == 1
    assert count_unique([1, 2, 3, 4]) == 4
    assert count_unique([]) == 0

# test_count_unique()


# --- Zadanie 2 ---

def has_duplicates(licences: list[int]) -> bool:
    """
    Czy na liście numerów rejestracyjnych jakiś numer się powtarza?

    Spróbuj rozwiązać bez pętli.

    Przykłady:
        [1234, 777, 1234]  ->  True
        [1234, 777, 9]     ->  False
    """
    # seen = set()
    # for licence in licences:
    #     if licence in seen:
    #         return True
    #     seen.add(licence)
    # return False

    return len(set(licences)) != len(licences)


def test_has_duplicates():
    assert has_duplicates([1234, 777, 1234]) is True
    assert has_duplicates([1234, 777, 9]) is False
    assert has_duplicates([1, 2, 3, 4, 4]) is True
    assert has_duplicates([5]) is False
    assert has_duplicates([]) is False


# --- Zadanie 3 ---

def common_friends(friends_a: set[str], friends_b: set[str]) -> set[str]:
    """
    Dwie osoby mają swoje zbiory znajomych. Zwróć zbiór wspólnych znajomych.

    Przykład: {'Ewa', 'Jan', 'Ola'} i {'Jan', 'Ola', 'Piotr'}  ->  {'Jan', 'Ola'}
    """
    common = set()
    for friend_a in friends_a:
        if friend_a in friends_b:
            common.add(friend_a)
    return common


def test_common_friends():
    assert common_friends({'Ewa', 'Jan', 'Ola'}, {'Jan', 'Ola', 'Piotr'}) == {'Jan', 'Ola'}
    assert common_friends({'Ewa'}, {'Ewa'}) == {'Ewa'}
    assert common_friends({'Ewa'}, {'Jan'}) == set()
    assert common_friends(set(), {'Jan'}) == set()


# --- Zadanie 4 ---

def absent_students(enrolled: list[str], present: list[str]) -> set[str]:
    """
    Mamy listę osób zapisanych na kurs i listę osób obecnych na zajęciach.
    Zwróć zbiór osób zapisanych, które są nieobecne.

    Uwaga: na zajęcia mógł przyjść ktoś, kto nie jest zapisany. Takiej osoby nie zwracamy.

    Przykład: ['Ewa', 'Jan', 'Ola'] i ['Jan', 'Gość']  ->  {'Ewa', 'Ola'}
    """
    absent = set()
    for user in enrolled:
        if user not in present:
            absent.add(user)
    return absent


def test_absent_students():
    assert absent_students(['Ewa', 'Jan', 'Ola'], ['Jan', 'Gość']) == {'Ewa', 'Ola'}
    assert absent_students(['Ewa', 'Jan'], ['Jan', 'Ewa']) == set()
    assert absent_students(['Ewa', 'Jan'], []) == {'Ewa', 'Jan'}
    assert absent_students([], ['Gość']) == set()


# --- Zadanie 5 ---

def only_one_day(saturday: set[str], sunday: set[str]) -> set[str]:
    """
    Mamy zbiory osób obecnych w sobotę i w niedzielę.
    Zwróć zbiór osób, które były obecne dokładnie w jednym z tych dni.

    Przykład: {'Ewa', 'Jan'} i {'Jan', 'Ola'}  ->  {'Ewa', 'Ola'}   (Jan był w oba dni)
    """
    ...


def test_only_one_day():
    assert only_one_day({'Ewa', 'Jan'}, {'Jan', 'Ola'}) == {'Ewa', 'Ola'}
    assert only_one_day({'Ewa'}, {'Jan'}) == {'Ewa', 'Jan'}
    assert only_one_day({'Ewa', 'Jan'}, {'Ewa', 'Jan'}) == set()
    assert only_one_day({'Ewa', 'Jan'}, set()) == {'Ewa', 'Jan'}


# --- Zadanie 6 ---

def first_repeated(numbers: list[int]) -> int:
    """
    Przeglądamy liczby od lewej do prawej. Zwróć pierwszą liczbę, która pojawiła się już wcześniej.
    Jeśli żadna liczba się nie powtarza, zwróć -1.

    Podpowiedź: zapamiętuj w zbiorze liczby, które już były.

    Przykłady:
        [4, 7, 2, 7, 4]  ->  7    (druga 7 jest wcześniej niż druga 4)
        [1, 2, 3]        ->  -1
    """
    seen = set()
    for number in numbers:
        if number in seen:
            return number
        seen.add(number)
    return -1


def test_first_repeated():
    assert first_repeated([4, 7, 2, 7, 4]) == 7
    assert first_repeated([1, 2, 3]) == -1
    assert first_repeated([5, 5]) == 5
    assert first_repeated([1, 2, 3, 1]) == 1
    assert first_repeated([]) == -1
