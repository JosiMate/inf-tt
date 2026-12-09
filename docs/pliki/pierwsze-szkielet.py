# -*- coding: utf-8 -*-
"""
Czy ta liczba jest pierwsza? — szkielet do ćwiczeń.
Klasa 1, informatyka w zakresie rozszerzonym, PCEiKZ Szczucin.

Uzupełnij funkcje oznaczone słowem TODO, a potem uruchom ten plik.
Testy na dole sprawdzą twoje rozwiązanie i wypiszą, co przechodzi,
a co nie. Nie zmieniaj treści testów — zmieniaj funkcje.

Umowa co do wyników zadań 1 i 2: funkcja zwraca PARĘ
    (czy_pierwsza, liczba_dzielen)
Liczba dzieleń to liczba sprawdzeń n % d — także tego ostatniego,
które znalazło dzielnik. Dla n < 2 wynik to (False, 0).
"""


# ─────────────────────────────────────────────────────── ZADANIE 1
def pierwsza_naiwnie(n):
    """Sprawdza po kolei dzielniki d = 2, 3, …, n − 1.
    Przy pierwszym d, które dzieli n, kończy: liczba nie jest pierwsza.
    """
    dzielenia = 0
    # TODO
    return None, dzielenia


# ─────────────────────────────────────────────────────── ZADANIE 2
def pierwsza(n):
    """Jak wyżej, ale sprawdza tylko d, dla których d · d ≤ n.
    Pętla: d = 2; dopóki d * d <= n: …; d += 1
    """
    dzielenia = 0
    # TODO
    return None, dzielenia


# ─────────────────────────────────────────────────────── ZADANIE 3
def rozklad(n):
    """Rozkład liczby n ≥ 2 na czynniki pierwsze, od najmniejszego.
    rozklad(360) → [2, 2, 2, 3, 3, 5].
    Dopóki d dzieli n: dopisz d i podziel n przez d; potem zwiększ d.
    Gdy d · d > n, a n > 1, to n jest ostatnim czynnikiem.
    """
    czynniki = []
    # TODO
    return czynniki


# ─────────────────────────────────── ZADANIE 4 (na ocenę wyższą)
def sito(n):
    """Lista wszystkich liczb pierwszych ≤ n — sito Eratostenesa.
    Lista jest_pierwsza o długości n + 1, na początku same True
    (oprócz indeksów 0 i 1). Dla każdego p od 2, dopóki p · p ≤ n:
    jeżeli jest_pierwsza[p], wykreśl p·p, p·p + p, p·p + 2p, … ≤ n.
    Na końcu zbierz indeksy, przy których zostało True.
    """
    return []  # TODO


# ─────────────────────────────────── ZADANIE 5 (na ocenę wyższą)
def goldbach(n):
    """Dla parzystej n ≥ 4 zwraca parę liczb pierwszych (p, q),
    p ≤ q, p + q = n, z możliwie NAJMNIEJSZYM p.
    goldbach(28) → (5, 23).
    Użyj sita albo funkcji pierwsza.
    """
    return None  # TODO


# ═══════════════════════════════════════════════════════ TESTY
def _sprawdz(opis, otrzymane, oczekiwane):
    ok = otrzymane == oczekiwane
    print(f"  {'OK  ' if ok else 'ŹLE '} {opis} → {otrzymane!r}   (oczekiwane {oczekiwane!r})")
    return ok


def _bezpiecznie(funkcja, *argumenty):
    try:
        return funkcja(*argumenty)
    except Exception as blad:
        return f"błąd: {blad}"


def sprawdz():
    testy = [
        ("Zadanie 1 — naiwnie: (czy pierwsza, liczba dzieleń)", pierwsza_naiwnie, [
            ((2,), (True, 0)), ((9,), (False, 2)), ((97,), (True, 95)),
            ((1,), (False, 0)), ((91,), (False, 6)), ((1000,), (False, 1)),
        ]),
        ("Zadanie 2 — do pierwiastka", pierwsza, [
            ((2,), (True, 0)), ((9,), (False, 2)), ((97,), (True, 8)),
            ((1,), (False, 0)), ((91,), (False, 6)), ((25,), (False, 4)), ((9973,), (True, 98)),
        ]),
        ("Zadanie 3 — rozkład na czynniki", rozklad, [
            ((360,), [2, 2, 2, 3, 3, 5]), ((97,), [97]), ((2027,), [2027]),
            ((1001,), [7, 11, 13]), ((1024,), [2] * 10), ((998,), [2, 499]),
        ]),
        ("Zadanie 4 — sito Eratostenesa", sito, [
            ((30,), [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]), ((2,), [2]), ((1,), []),
            ((49,), [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]),
        ]),
        ("Zadanie 5 — Goldbach", goldbach, [
            ((4,), (2, 2)), ((28,), (5, 23)), ((100,), (3, 97)), ((128,), (19, 109)),
        ]),
    ]
    zaliczone = wszystkie = 0
    for naglowek, funkcja, przypadki in testy:
        print(naglowek)
        for argumenty, oczekiwane in przypadki:
            opis = f"{funkcja.__name__}{argumenty}".replace(",)", ")")
            zaliczone += _sprawdz(opis, _bezpiecznie(funkcja, *argumenty), oczekiwane)
            wszystkie += 1
        print()
    print(f"Zaliczone: {zaliczone} z {wszystkie}")
    if zaliczone == wszystkie:
        print("Wszystko działa. Uruchom porownaj().")


def porownaj():
    """Ile dzieleń wykonują obie funkcje dla kilku liczb pierwszych.
    Wywołaj ją, dopisując porownaj() na końcu pliku."""
    print(f"{'n':>10s} {'naiwnie':>10s} {'do √n':>8s}")
    for n in (97, 9973, 99991, 1000003):
        print(f"{n:10d} {pierwsza_naiwnie(n)[1]:10d} {pierwsza(n)[1]:8d}")


if __name__ == "__main__":
    sprawdz()
