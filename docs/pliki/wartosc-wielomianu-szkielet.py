# -*- coding: utf-8 -*-
"""
Obliczanie wartości wielomianu — szkielet do ćwiczeń.
Klasa 3, informatyka w zakresie rozszerzonym, PCEiKZ Szczucin.

Uzupełnij funkcje oznaczone słowem TODO, a potem uruchom ten plik.
Testy na dole sprawdzą twoje rozwiązanie i wypiszą, co przechodzi,
a co nie. Nie zmieniaj treści testów — zmieniaj funkcje.

Wielomian zapisujemy jako listę współczynników OD NAJWYŻSZEJ POTĘGI:
  2x³ − 6x² + 2x − 1   →   [2, -6, 2, -1]
Brakujące potęgi mają współczynnik 0: x² → [1, 0, 0].
Lista nie jest pusta; stopień wielomianu to len(wsp) − 1.
"""


# ─────────────────────────────────────────────────────── ZADANIE 1
def wartosc_naiwnie(wsp, x):
    """Wartość wielomianu w punkcie x — algorytm naiwny.

    Dla każdego wyrazu a·xᵏ policz potęgę xᵏ od początku, mnożąc x
    przez siebie k razy (bez operatora ** i bez pow), potem pomnóż przez
    współczynnik a. Zwróć sumę wyrazów.
    """
    return None  # TODO


# ─────────────────────────────────────────────────────── ZADANIE 2
def horner(wsp, x):
    """Wartość wielomianu w punkcie x — schemat Hornera.

    Zacznij od najwyższego współczynnika; dla każdego następnego
    współczynnika a podstaw  wynik = wynik · x + a.
    """
    return None  # TODO


# ─────────────────────────────────────────────────────── ZADANIE 3
def liczba_mnozen(stopien):
    """Ile mnożeń wykonują oba algorytmy dla wielomianu danego stopnia.

    Zwróć parę (naiwnie, horner). Liczymy tak:
      • algorytm naiwny: xᵏ kosztuje k − 1 mnożeń (x¹ = x bez mnożenia),
        a mnożenie przez współczynnik to jeszcze jedno; wyraz wolny
        nie kosztuje nic;
      • schemat Hornera: jedno mnożenie na każdy współczynnik poza pierwszym.
    Podpowiedź: zsumuj koszty wyrazów od stopnia `stopien` do 1.
    """
    return None, None  # TODO


# ─────────────────────────────────────────────────────── ZADANIE 4
CYFRY = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"   # wartość cyfry = jej miejsce


def na_dziesietny(napis, podstawa):
    """Liczba zapisana w systemie o danej podstawie → liczba dziesiętna.

    Napis składa się z cyfr 0–9 i wielkich liter A–Z (CYFRY.index(znak)
    daje wartość cyfry). Użyj schematu Hornera: cyfry to współczynniki,
    a x to podstawa systemu. Nie używaj int(napis, podstawa).
    """
    return None  # TODO


# ─────────────────────────────────────────────────────── ZADANIE 5
def potega(a, n):
    """aⁿ szybkim potęgowaniem (n ≥ 1). Zwróć parę (wynik, liczba mnożeń).

    Weź zapis dwójkowy wykładnika (bin(n)[2:]); zaczynasz od a (pierwsza
    jedynka). Dla każdego kolejnego bitu: podnieś wynik do kwadratu
    (jedno mnożenie), a gdy bit to 1, pomnóż jeszcze przez a (drugie).
    Nie używaj operatora ** ani pow.
    """
    return None, None  # TODO


# ─────────────────────────────────────────────────────── ZADANIE 6
def podziel(wsp, c):
    """Dzielenie wielomianu przez (x − c) schematem Hornera.

    Zwróć parę (iloraz, reszta): iloraz to lista współczynników
    (o jeden krótsza niż wsp), reszta to liczba. Kolejne wartości
    z tabelki Hornera to współczynniki ilorazu, a ostatnia — reszta.
    """
    return None, None  # TODO


# ═══════════════════════════════════════════════════════ TESTY
def _test(opis, funkcja, oczekiwane):
    """Wywołuje funkcję bez argumentów (lambda) i porównuje wynik."""
    try:
        wynik = funkcja()
        ok = wynik == oczekiwane
    except Exception as blad:
        wynik, ok = f"błąd: {blad}", False
    print(f"  {'OK  ' if ok else 'ŹLE '} {opis:34s} → {wynik}   (oczekiwane {oczekiwane})")
    return ok


def sprawdz():
    z, w = 0, 0

    def licz(ok):
        nonlocal z, w
        z, w = z + ok, w + 1

    print("Zadanie 1 — algorytm naiwny")
    for wsp, x, oczek in [([2, -6, 2, -1], 3, 5), ([1, 0, 0], 5, 25),
                          ([7], 4, 7), ([1, 1, 1, 1, 1], 2, 31),
                          ([1, 0, -3, 1, 5], -2, 7)]:
        licz(_test(f"wartosc_naiwnie({wsp}, {x})", lambda: wartosc_naiwnie(wsp, x), oczek))

    print("\nZadanie 2 — schemat Hornera")
    for wsp, x, oczek in [([2, -6, 2, -1], 3, 5), ([1, 0, 0], 5, 25),
                          ([7], 4, 7), ([1] * 11, 2, 2047),
                          ([1, 0, -3, 1, 5], -2, 7)]:
        licz(_test(f"horner({wsp}, {x})", lambda: horner(wsp, x), oczek))

    print("\nZadanie 3 — liczba mnożeń (naiwnie, Horner)")
    for n, oczek in [(1, (1, 1)), (2, (3, 2)), (3, (6, 3)), (10, (55, 10)), (100, (5050, 100))]:
        licz(_test(f"liczba_mnozen({n})", lambda: liczba_mnozen(n), oczek))

    print("\nZadanie 4 — zamiana na system dziesiętny")
    for napis, p, oczek in [("1011", 2, 11), ("FF", 16, 255), ("777", 8, 511),
                            ("1A3", 16, 419), ("0", 2, 0), ("Z", 36, 35)]:
        licz(_test(f"na_dziesietny({napis!r}, {p})", lambda: na_dziesietny(napis, p), oczek))

    print("\nZadanie 5 — szybkie potęgowanie (wynik, mnożenia)")
    for a, n, oczek in [(3, 13, (1594323, 5)), (2, 10, (1024, 4)), (7, 1, (7, 0)),
                        (5, 2, (25, 1)), (2, 1000, (2 ** 1000, 14))]:
        licz(_test(f"potega({a}, {n})", lambda: potega(a, n), oczek))

    print("\nZadanie 6 — dzielenie przez (x − c)")
    for wsp, c, oczek in [([1, -6, 11, -6], 1, ([1, -5, 6], 0)),
                          ([1, -6, 11, -6], 4, ([1, -2, 3], 6)),
                          ([2, -6, 2, -1], 3, ([2, 0, 2], 5)),
                          ([1, 0, 0], 5, ([1, 5], 25)),
                          ([3], 2, ([], 3))]:
        licz(_test(f"podziel({wsp}, {c})", lambda: podziel(wsp, c), oczek))

    print(f"\nZaliczone: {z} z {w}")
    if z == w:
        print("Wszystko działa. Przepisz wyniki i odpowiedzi do karty pracy.")


if __name__ == "__main__":
    sprawdz()
