from random import randint, seed

seed(42)

def get_random_rods(n_elems) -> list[int]:
    res = []
    for _ in range(n_elems):
        res.append(randint(1,100))
    return res


def can_build_rod(rods: list[int], target: int) -> bool:
    """
    Drewniane pręty: czy sklejając dokładnie 2 pręty z listy otrzymamy pręt o długości `target`?

    Prętów nie wolno ciąć, a każdego pręta z listy możemy użyć najwyżej raz.

    Przykłady (target = 50):
        [20, 70, 30]  ->  True    (20 + 30)
        [25, 10, 25]  ->  True    (25 + 25, to dwa różne pręty)
        [25, 40]      ->  False   (pręt 25 mamy tylko jeden)
        [50, 10]      ->  False   (muszą być dokładnie 2 pręty)
        [10, 15, 25]  ->  False   (potrzebne byłyby 3 pręty)
    """
    for i in range(len(rods)):
        for j in range(i + 1, len(rods)):  # od i + 1, żeby nie użyć dwa razy tego samego pręta
            if rods[i] + rods[j] == target:
                return True
    return False


if __name__ == '__main__':
    # zadanie - sprawdzic czy z wylosowanej listy mozna stworzyc pret dlugosci 50 (z dokladnie 2 pretow)
    rods = get_random_rods(10)
    print(rods)
    print(can_build_rod(rods, 50))
