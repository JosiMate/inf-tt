# -*- coding: utf-8 -*-
"""
Czy to jest palindrom? — szkielet do ćwiczeń.
Klasa 1, informatyka w zakresie rozszerzonym, PCEiKZ Szczucin.

Uzupełnij funkcje oznaczone słowem TODO, a potem uruchom ten plik.
Testy na dole sprawdzą twoje rozwiązanie i wypiszą, co przechodzi,
a co nie. Nie zmieniaj treści testów — zmieniaj funkcje.

Nie używaj wycinka [::-1] ani funkcji reversed() — odwracanie i
porównywanie masz napisać sam, pętlą.
"""


# ─────────────────────────────────────────────────────── ZADANIE 1
def odwroc(napis):
    """Zwraca napis zapisany od końca. odwroc("kot") → "tok".
    Dopisuj kolejne znaki Z PRZODU wyniku.
    """
    wynik = ""
    # TODO
    return wynik


# ─────────────────────────────────────────────────────── ZADANIE 2
def czy_palindrom(napis):
    """Zwraca True, gdy napis czytany od końca jest taki sam.
    Porównuj znaki parami od zewnątrz do środka: napis[i] z
    napis[len(napis) - 1 - i]. Przy pierwszej różnicy zwróć False.
    Pusty napis i napis jednoznakowy są palindromami.
    """
    return None  # TODO


# ─────────────────────────────────────────────────────── ZADANIE 3
def oczysc(tekst):
    """Zwraca tekst zapisany małymi literami, z którego usunięto
    wszystko oprócz liter i cyfr (spacje, przecinki, wykrzykniki…).
    oczysc("Kobyła ma mały bok!") → "kobyłamamałybok".
    Przydatne: znak.isalnum(), znak.lower().
    """
    wynik = ""
    # TODO
    return wynik


def czy_palindrom_zdanie(tekst):
    """Czy zdanie jest palindromem, gdy pominąć wielkość liter,
    spacje i znaki interpunkcyjne? Gotowe — działa, gdy działają
    zadania 2 i 3.
    """
    return czy_palindrom(oczysc(tekst))


# ─────────────────────────────────── ZADANIE 4 (na ocenę wyższą)
def czy_palindrom_w_systemie(n, p):
    """Czy liczba naturalna n zapisana w systemie o podstawie p
    (2 ≤ p ≤ 10) jest palindromem? Zapisz n w tym systemie dzieleniem
    z resztą (jak w poprzednim temacie), potem użyj czy_palindrom.
    Przykład: 9 = 1001₂ → True, 10 = 1010₂ → False.
    """
    return None  # TODO


# ─────────────────────────────────── ZADANIE 5 (na ocenę wyższą)
def najdluzszy_palindrom(napis):
    """Zwraca najdłuższy spójny fragment napisu, który jest
    palindromem. Gdy jest kilka równie długich — pierwszy od lewej.
    Dla pustego napisu zwraca "".
    Pomysł: każdą pozycję (i każdą przerwę między sąsiednimi znakami)
    potraktuj jako środek i rozszerzaj w obie strony, dopóki znaki
    po obu stronach są równe.
    Przykład: najdluzszy_palindrom("abrakadabra") → "aka".
    """
    return ""  # TODO


# ═══════════════════════════════════════════════════════ TESTY
def _sprawdz(opis, otrzymane, oczekiwane):
    ok = otrzymane == oczekiwane and type(otrzymane) is type(oczekiwane)
    print(f"  {'OK  ' if ok else 'ŹLE '} {opis} → {otrzymane!r}   (oczekiwane {oczekiwane!r})")
    return ok


def _bezpiecznie(funkcja, *argumenty):
    try:
        return funkcja(*argumenty)
    except Exception as blad:
        return f"błąd: {blad}"


def sprawdz():
    testy = [
        ("Zadanie 1 — odwracanie", odwroc, [
            (("kot",), "tok"), (("Python",), "nohtyP"), (("a",), "a"), (("",), ""),
        ]),
        ("Zadanie 2 — palindrom", czy_palindrom, [
            (("kajak",), True), (("potop",), True), (("abba",), True), (("kot",), False),
            (("ab",), False), (("a",), True), (("",), True), (("Kajak",), False), (("abca",), False),
        ]),
        ("Zadanie 3 — czyszczenie i zdania", oczysc, [
            (("Kobyła ma mały bok!",), "kobyłamamałybok"), (("A, b. C?",), "abc"), (("R2-D2",), "r2d2"),
        ]),
        ("Zadanie 3 — zdania (czy_palindrom_zdanie)", czy_palindrom_zdanie, [
            (("Kobyła ma mały bok.",), True), (("A to kanapa pana Kota",), True),
            (("Ala ma kota",), False), (("Kajak",), True),
        ]),
        ("Zadanie 4 — palindrom w systemie p", czy_palindrom_w_systemie, [
            ((9, 2), True), ((10, 2), False), ((585, 10), True), ((585, 2), True),
            ((0, 2), True), ((6, 2), False), ((10, 3), True),
        ]),
        ("Zadanie 5 — najdłuższy palindrom", najdluzszy_palindrom, [
            (("abrakadabra",), "aka"), (("kajakarz",), "kajak"), (("abba",), "abba"),
            (("abc",), "a"), (("",), ""), (("xyzzyx",), "xyzzyx"), (("anannas",), "anna"),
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
