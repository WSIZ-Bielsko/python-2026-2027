def total_score(scores: list[int]) -> int:
    """
    Skoki narciarskie: suma not sędziowskich bez dwóch skrajnych.

    Z listy not odrzucamy jedną najwyższą i jedną najniższą, a pozostałe sumujemy.
    Jeśli najwyższa (lub najniższa) nota powtarza się, odrzucamy tylko jedną z nich.
    Zakładamy, że lista zawiera co najmniej 2 noty.

    Przykłady:
        [2, 4, 8, 2, 1, 7]  ->  15   (odrzucamy 8 i 1)
        [5, 8, 8, 3]        ->  13   (odrzucamy jedną 8 i 3)
    """
    return sum(scores) - max(scores) - min(scores)


if __name__ == '__main__':
    w = [2,4,8,2,1,7]
    print(w)
    w.sort(reverse=True)
    print(w)
    print(total_score(w))  # 15
