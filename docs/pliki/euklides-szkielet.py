# -*- coding: utf-8 -*-
"""
Algorytm Euklidesa i działania na ułamkach — szkielet do ćwiczeń.
Klasa 1, informatyka w zakresie rozszerzonym, PCEiKZ Szczucin.

Uzupełnij funkcje oznaczone słowem TODO, a potem uruchom ten plik.
Testy na dole sprawdzą twoje rozwiązanie i wypiszą, co przechodzi,
a co nie. Nie zmieniaj treści testów — zmieniaj funkcje.

Nie używaj math.gcd, math.lcm ani modułu fractions — to dokładnie te
algorytmy, które masz napisać. Ułamek to para (licznik, mianownik).
"""


# ─────────────────────────────────────────────────────── ZADANIE 1
def nwd_odejmowanie(a, b):
    """NWD liczb a, b ≥ 1 — wersja z odejmowaniem.
    Dopóki a != b: od większej liczby odejmij mniejszą.
    Zwraca PARĘ (nwd, liczba odejmowań).
    nwd_odejmowanie(84, 90) → (6, 14): 90 − 84, potem 13 razy 84 − 6 … .
    """
    kroki = 0
    # TODO
    return None, kroki


# ─────────────────────────────────────────────────────── ZADANIE 2
def nwd(a, b):
    """NWD liczb a, b ≥ 0 (nie obie zero) — wersja z resztą z dzielenia.
    Dopóki b != 0: (a, b) = (b, a % b). Wynik to a.
    Zwraca PARĘ (nwd, liczba obliczeń reszty).
    """
    kroki = 0
    # TODO
    return None, kroki


def nww(a, b):
    """NWW liczb a, b ≥ 1. Skorzystaj z nwd: a · b = NWD · NWW.
    Pamiętaj, że nwd zwraca parę — potrzebny jest jej pierwszy element.
    """
    return None  # TODO


# ─────────────────────────────────────────────────────── ZADANIE 3
def skroc(licznik, mianownik):
    """Skraca ułamek do postaci nieskracalnej. Mianownik ≠ 0.
    Znak trzymamy w liczniku: mianownik wyniku jest zawsze dodatni.
    skroc(6, -8) → (-3, 4), skroc(0, 5) → (0, 1).
    Uwaga: nwd liczy się dla liczb nieujemnych — użyj abs().
    """
    return None  # TODO


# ─────────────────────────────────────────────────────── ZADANIE 4
def dodaj_ulamki(l1, m1, l2, m2):
    """Suma l1/m1 + l2/m2 w postaci nieskracalnej.
    Wspólny mianownik: NWW(m1, m2). Mianowniki są dodatnie.
    """
    return None  # TODO


def pomnoz_ulamki(l1, m1, l2, m2):
    """Iloczyn l1/m1 · l2/m2 w postaci nieskracalnej."""
    return None  # TODO


# ─────────────────────────────────── ZADANIE 5 (na ocenę wyższą)
def egipski(licznik, mianownik):
    """Rozkład ułamka 0 < licznik/mianownik < 1 na sumę RÓŻNYCH ułamków
    z licznikiem 1 (ułamek egipski) metodą zachłanną: w każdym kroku
    weź największy ułamek 1/k, który się mieści, czyli
    k = mianownik // licznik zaokrąglone W GÓRĘ, i odejmij go.
    Zwraca listę mianowników. egipski(4, 13) → [4, 18, 468].
    """
    return []  # TODO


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
        ("Zadanie 1 — NWD przez odejmowanie: (nwd, odejmowań)", nwd_odejmowanie, [
            ((84, 90), (6, 14)), ((1071, 462), (21, 11)), ((7, 7), (7, 0)),
            ((1, 100), (1, 99)), ((89, 55), (1, 9)),
        ]),
        ("Zadanie 2 — NWD z resztą: (nwd, reszt)", nwd, [
            ((84, 90), (6, 3)), ((1071, 462), (21, 3)), ((7, 7), (7, 1)),
            ((1, 100), (1, 2)), ((89, 55), (1, 9)), ((12, 0), (12, 0)),
        ]),
        ("Zadanie 2 — NWW", nww, [
            ((4, 6), 12), ((84, 90), 1260), ((7, 13), 91), ((12, 36), 36),
        ]),
        ("Zadanie 3 — skracanie", skroc, [
            ((6, 8), (3, 4)), ((6, -8), (-3, 4)), ((-6, -8), (3, 4)),
            ((0, 5), (0, 1)), ((462, 1071), (22, 51)), ((7, 1), (7, 1)),
        ]),
        ("Zadanie 4 — dodawanie ułamków", dodaj_ulamki, [
            ((1, 2, 1, 3), (5, 6)), ((1, 6, 1, 3), (1, 2)), ((3, 4, 1, 4), (1, 1)),
            ((1, 2, -1, 2), (0, 1)), ((5, 12, 7, 18), (29, 36)),
        ]),
        ("Zadanie 4 — mnożenie ułamków", pomnoz_ulamki, [
            ((2, 3, 3, 4), (1, 2)), ((-1, 2, 2, 5), (-1, 5)), ((7, 9, 9, 7), (1, 1)),
        ]),
        ("Zadanie 5 — ułamek egipski", egipski, [
            ((4, 13), [4, 18, 468]), ((2, 3), [2, 6]), ((1, 7), [7]), ((5, 6), [2, 3]),
            ((3, 7), [3, 11, 231]),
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
        print("Wszystko działa.")


if __name__ == "__main__":
    sprawdz()
