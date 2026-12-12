"""
Zbiory: 6 trudnych zadań.

W każdej funkcji zamień `...` na swoje rozwiązanie. Elementy zbiorów, których potrzebujesz, są w `sets_and_dicts.md`.
Zanim zaczniesz pisać kod, rozwiąż przykład na kartce. Warto też dopisać własne funkcje pomocnicze.
Sprawdzenie (w głównym folderze projektu):  pytest src/python_2026/dec_12/sets_tasks_hard.py
"""


# --- Zadanie 1 ---

def possible_sums(coins: list[int]) -> set[int]:
    """
    Jakie kwoty można zapłacić, używając co najmniej jednej monety z listy?

    Każdej monety można użyć najwyżej raz. Płacimy dokładnie, bez reszty.

    Podpowiedź: przeglądaj monety po kolei. Co nowego można zapłacić, gdy dochodzi kolejna moneta?
    Uwaga: nie można dodawać elementów do zbioru, po którym właśnie przechodzi pętla `for`.

    Przykład: [1, 2, 5]  ->  {1, 2, 3, 5, 6, 7, 8}   (nie da się zapłacić 4)
    """
    ...


def test_possible_sums():
    assert possible_sums([1, 2, 5]) == {1, 2, 3, 5, 6, 7, 8}
    assert possible_sums([5]) == {5}
    assert possible_sums([2, 2, 2]) == {2, 4, 6}
    assert possible_sums([10, 1]) == {1, 10, 11}
    assert possible_sums([]) == set()


# --- Zadanie 2 ---

def longest_unique_fragment(text: str) -> int:
    """
    Podaj długość najdłuższego fragmentu tekstu (kolejnych znaków), w którym żaden znak się nie powtarza.

    Przykłady:
        'abcab'  ->  3   ('abc')
        'kajak'  ->  3   ('kaj' albo 'jak')
        'aaaa'   ->  1
    """
    ...


def test_longest_unique_fragment():
    assert longest_unique_fragment('abcab') == 3
    assert longest_unique_fragment('kajak') == 3
    assert longest_unique_fragment('aaaa') == 1
    assert longest_unique_fragment('dvdf') == 3  # 'vdf'
    assert longest_unique_fragment('abba') == 2
    assert longest_unique_fragment('abacad') == 3  # 'bac' albo 'cad'
    assert longest_unique_fragment('python') == 6
    assert longest_unique_fragment('') == 0


# --- Zadanie 3 ---

def longest_streak(days: list[int]) -> int:
    """
    Aplikacja do nauki zapisuje numery dni, w których użytkownik się uczył.
    Numery są w dowolnej kolejności i mogą się powtarzać.
    Podaj długość najdłuższej serii dni następujących bezpośrednio po sobie.

    Przykład: [10, 4, 20, 1, 3, 2, 3]  ->  4   (dni 1, 2, 3, 4)
    """
    ...


def test_longest_streak():
    assert longest_streak([10, 4, 20, 1, 3, 2, 3]) == 4
    assert longest_streak([1, 2, 3, 7, 8]) == 3
    assert longest_streak([1, 2, 10, 11, 12, 13]) == 4
    assert longest_streak([5, 5, 5]) == 1
    assert longest_streak([10, 30, 20]) == 1
    assert longest_streak([]) == 0


# --- Zadanie 4 ---

def is_sudoku_solved(rows: list[str]) -> bool:
    """
    Czy sudoku jest poprawnie rozwiązane? Cyfry od 1 do 9 nie mogą się powtarzać:
        - w żadnym wierszu,
        - w żadnej kolumnie,
        - w żadnym z dziewięciu kwadratów 3 x 3.

    Plansza to 9 napisów po 9 znaków. Zakładamy, że są w nich tylko cyfry od 1 do 9.
    Cyfrę z wiersza r i kolumny c odczytasz tak: rows[r][c]

    Podpowiedź: range(0, 9, 3) daje kolejno 0, 3, 6, czyli początki kwadratów.
    """
    ...


def test_is_sudoku_solved():
    good = [
        '123456789',
        '456789123',
        '789123456',
        '234567891',
        '567891234',
        '891234567',
        '345678912',
        '678912345',
        '912345678',
    ]
    assert is_sudoku_solved(good) is True

    # błąd tylko w wierszach (zamienione dwie cyfry w pierwszej kolumnie)
    assert is_sudoku_solved(['423456789', '156789123'] + good[2:]) is False

    # błąd tylko w kolumnach (zamienione dwie cyfry w pierwszym wierszu)
    assert is_sudoku_solved(['213456789'] + good[1:]) is False

    # błąd tylko w kwadratach
    bad_squares = [
        '123456789',
        '234567891',
        '345678912',
        '456789123',
        '567891234',
        '678912345',
        '789123456',
        '891234567',
        '912345678',
    ]
    assert is_sudoku_solved(bad_squares) is False


# --- Zadanie 5 ---

def who_hears_gossip(friendships: list[tuple[str, str]], start: str) -> set[str]:
    """
    Osoba `start` zna plotkę. Każdy, kto ją usłyszy, opowiada ją wszystkim swoim znajomym.
    Zwróć zbiór wszystkich osób, które poznają plotkę (razem z osobą `start`).

    Każda para na liście to dwoje znajomych. Znajomość działa w obie strony.

    Podpowiedź: jedno przejście po liście par może nie wystarczyć. Ile przejść wystarczy na pewno?

    Przykład: [('Jan', 'Ola'), ('Ewa', 'Jan'), ('Piotr', 'Zofia')], start = 'Ewa'  ->  {'Ewa', 'Jan', 'Ola'}
    """
    ...


def test_who_hears_gossip():
    friendships = [('Jan', 'Ola'), ('Ewa', 'Jan'), ('Piotr', 'Zofia')]
    assert who_hears_gossip(friendships, 'Ewa') == {'Ewa', 'Jan', 'Ola'}
    assert who_hears_gossip(friendships, 'Ola') == {'Ewa', 'Jan', 'Ola'}
    assert who_hears_gossip(friendships, 'Zofia') == {'Piotr', 'Zofia'}
    assert who_hears_gossip(friendships, 'Adam') == {'Adam'}
    assert who_hears_gossip([], 'Ewa') == {'Ewa'}

    chain = [('E', 'F'), ('D', 'E'), ('C', 'D'), ('B', 'C'), ('A', 'B')]
    assert who_hears_gossip(chain, 'A') == {'A', 'B', 'C', 'D', 'E', 'F'}
    assert who_hears_gossip(chain, 'F') == {'A', 'B', 'C', 'D', 'E', 'F'}


# --- Zadanie 6 ---

def next_generation(alive: set[tuple[int, int]]) -> set[tuple[int, int]]:
    """
    Gra w życie. Na nieskończonej planszy każde pole (x, y) jest żywe albo martwe.
    Zbiór `alive` zawiera wszystkie żywe pola. Zwróć zbiór żywych pól w następnym kroku.

    Każde pole ma 8 sąsiadów (także po skosie). Wszystkie pola zmieniają się jednocześnie:
        - żywe pole przeżywa, jeśli ma 2 albo 3 żywych sąsiadów, a w przeciwnym razie umiera,
        - martwe pole ożywa, jeśli ma dokładnie 3 żywych sąsiadów.

    Uwaga: nie zmieniaj przekazanego zbioru.

    Podpowiedź: zacznij od funkcji, która zwraca zbiór 8 sąsiadów jednego pola.
    Potem zastanów się, które pola w ogóle mogą być żywe w następnym kroku.

    Przykład: {(0, 0), (1, 0), (2, 0)}  ->  {(1, -1), (1, 0), (1, 1)}   (linia pozioma zmienia się w pionową)
    """
    ...


def test_next_generation():
    horizontal = {(0, 0), (1, 0), (2, 0)}
    vertical = {(1, -1), (1, 0), (1, 1)}
    assert next_generation(horizontal) == vertical
    assert horizontal == {(0, 0), (1, 0), (2, 0)}  # bez zmian
    assert next_generation(vertical) == horizontal

    square = {(0, 0), (0, 1), (1, 0), (1, 1)}
    assert next_generation(square) == square  # kwadrat się nie zmienia

    assert next_generation({(5, 5)}) == set()  # samotne pole umiera
    assert next_generation(set()) == set()


def test_next_generation_glider():
    # "szybowiec": po 4 krokach ma ten sam kształt, przesunięty o 1 w obu kierunkach
    glider = {(1, 0), (2, 1), (0, 2), (1, 2), (2, 2)}
    board = glider
    for _ in range(4):
        board = next_generation(board)
    assert board == {(2, 1), (3, 2), (1, 3), (2, 3), (3, 3)}
