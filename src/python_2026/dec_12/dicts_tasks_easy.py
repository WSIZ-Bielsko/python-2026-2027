"""
Słowniki: 6 prostych zadań.

W każdej funkcji zamień `...` na swoje rozwiązanie. Wszystko, czego potrzebujesz, jest w `sets_and_dicts.md`.
Sprawdzenie (w głównym folderze projektu):  pytest src/python_2026/dec_12/dicts_tasks_easy.py
"""


# --- Zadanie 1 ---

def get_price(prices: dict[str, int], product: str) -> int:
    """
    Zwróć cenę produktu. Jeśli produktu nie ma w cenniku, zwróć 0.

    Przykład: dla cennika {'chleb': 6, 'mleko': 4}
        'mleko'  ->  4
        'kawa'   ->  0
    """
    ...


def test_get_price():
    prices = {'chleb': 6, 'mleko': 4}
    assert get_price(prices, 'mleko') == 4
    assert get_price(prices, 'chleb') == 6
    assert get_price(prices, 'kawa') == 0
    assert get_price({}, 'chleb') == 0


# --- Zadanie 2 ---

def total_price(prices: dict[str, int], basket: list[str]) -> int:
    """
    Ile zapłacimy za wszystkie produkty w koszyku?

    Produkt może być w koszyku kilka razy. Zakładamy, że każdy produkt z koszyka jest w cenniku.

    Przykład: {'chleb': 6, 'mleko': 4} i ['mleko', 'chleb', 'mleko']  ->  14   (4 + 6 + 4)
    """
    ...


def test_total_price():
    prices = {'chleb': 6, 'mleko': 4, 'kawa': 30}
    assert total_price(prices, ['mleko', 'chleb', 'mleko']) == 14
    assert total_price(prices, ['kawa']) == 30
    assert total_price(prices, []) == 0


# --- Zadanie 3 ---

def count_votes(votes: list[str]) -> dict[str, int]:
    """
    Policz, ile głosów dostała każda osoba.

    Przykład: ['Ewa', 'Jan', 'Ewa']  ->  {'Ewa': 2, 'Jan': 1}
    """
    ...


def test_count_votes():
    assert count_votes(['Ewa', 'Jan', 'Ewa']) == {'Ewa': 2, 'Jan': 1}
    assert count_votes(['Ola', 'Ola', 'Ola']) == {'Ola': 3}
    assert count_votes([]) == {}


# --- Zadanie 4 ---

def get_adults(ages: dict[str, int]) -> list[str]:
    """
    Słownik zawiera pary imię -> wiek. Zwróć listę imion osób, które mają co najmniej 18 lat.

    Zachowaj kolejność ze słownika.

    Przykład: {'Ewa': 25, 'Jan': 12, 'Ola': 18}  ->  ['Ewa', 'Ola']
    """
    ...


def test_get_adults():
    assert get_adults({'Ewa': 25, 'Jan': 12, 'Ola': 18}) == ['Ewa', 'Ola']
    assert get_adults({'Jan': 17}) == []
    assert get_adults({'Ola': 40, 'Ewa': 30}) == ['Ola', 'Ewa']
    assert get_adults({}) == []


# --- Zadanie 5 ---

def oldest_person(ages: dict[str, int]) -> str:
    """
    Słownik zawiera pary imię -> wiek. Zwróć imię najstarszej osoby.

    Zakładamy, że słownik nie jest pusty i że tylko jedna osoba ma największy wiek.

    Przykład: {'Ewa': 25, 'Jan': 61, 'Ola': 18}  ->  'Jan'
    """
    ...


def test_oldest_person():
    assert oldest_person({'Ewa': 25, 'Jan': 61, 'Ola': 18}) == 'Jan'
    assert oldest_person({'Ewa': 70, 'Jan': 61}) == 'Ewa'
    assert oldest_person({'Ewa': 7, 'Jan': 8, 'Ola': 9}) == 'Ola'
    assert oldest_person({'Ewa': 25}) == 'Ewa'


# --- Zadanie 6 ---

def traffic_per_network(usages: list[tuple[str, int]]) -> dict[str, int]:
    """
    Każdy element listy to para: (nazwa sieci WiFi, liczba pobranych MB).
    Policz, ile MB pobrano łącznie w każdej sieci.

    Podpowiedź: po parach można przejść tak:  for network, mb in usages:

    Przykład: [('eduroam', 100), ('Dorm-Net', 20), ('eduroam', 50)]  ->  {'eduroam': 150, 'Dorm-Net': 20}
    """
    ...


def test_traffic_per_network():
    usages = [('eduroam', 100), ('Dorm-Net', 20), ('eduroam', 50)]
    assert traffic_per_network(usages) == {'eduroam': 150, 'Dorm-Net': 20}
    assert traffic_per_network([('eduroam', 5)]) == {'eduroam': 5}
    assert traffic_per_network([]) == {}
