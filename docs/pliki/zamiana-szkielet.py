# -*- coding: utf-8 -*-
"""
Algorytmy zamiany reprezentacji liczb — szkielet do ćwiczeń.
Klasa 1, informatyka w zakresie rozszerzonym, PCEiKZ Szczucin.

Uzupełnij funkcje oznaczone słowem TODO, a potem uruchom ten plik.
Testy na dole sprawdzą twoje rozwiązanie i wypiszą, co przechodzi,
a co nie. Nie zmieniaj treści testów — zmieniaj funkcje.

Nie używaj int(napis, p), bin(), oct(), hex() ani format() — te funkcje
robią za ciebie dokładnie to, czego masz się nauczyć. Wolno ci ich użyć
do sprawdzenia wyniku w osobnym okienku.
"""

CYFRY = "0123456789ABCDEF"


# ─────────────────────────────────────────────────────── ZADANIE 1
def na_dziesietny(napis, p):
    """Zamienia napis zapisany w systemie o podstawie p (2 ≤ p ≤ 16)
    na liczbę całkowitą. Schemat Hornera:
        wynik = 0
        dla każdej cyfry od LEWEJ:  wynik = wynik * p + wartość cyfry
    Wartość cyfry: CYFRY.index(cyfra) — dla "A" to 10, dla "F" to 15.
    Przykład: na_dziesietny("1011", 2) → 11, na_dziesietny("FF", 16) → 255.
    """
    wynik = 0
    # TODO
    return wynik


# ─────────────────────────────────────────────────────── ZADANIE 2
def z_dziesietnego(n, p):
    """Zamienia liczbę naturalną n na napis w systemie o podstawie p.
    Dziel n przez p, dopóki n > 0; reszty to cyfry od PRAWEJ.
    Cyfra o wartości r to CYFRY[r]. Dla n = 0 wynik to "0".
    Przykład: z_dziesietnego(45, 2) → "101101", z_dziesietnego(255, 16) → "FF".
    """
    napis = ""
    # TODO
    return napis


# ─────────────────────────────────────────────────────── ZADANIE 3
def zamien(napis, p, q):
    """Zamienia napis z systemu o podstawie p na system o podstawie q.
    Przykład: zamien("777", 8, 16) → "1FF".
    """
    return ""  # TODO


# ─────────────────────────────────── ZADANIE 4 (na ocenę wyższą)
def dwojkowy_na_szesnastkowy(bity):
    """Zamienia napis dwójkowy na szesnastkowy BEZ przechodzenia przez
    system dziesiętny: dopisz z lewej zera, aż długość będzie
    wielokrotnością 4, potem każdą czwórkę bitów zamień na jedną cyfrę.
    Przykład: dwojkowy_na_szesnastkowy("101101101111") → "B6F",
              dwojkowy_na_szesnastkowy("11111") → "1F".
    """
    wynik = ""
    # TODO
    return wynik


# ─────────────────────────────────── ZADANIE 5 (na ocenę wyższą)
def ulamek_dwojkowo(licznik, mianownik, k):
    """Zapisuje ułamek licznik/mianownik (0 ≤ licznik < mianownik)
    w systemie dwójkowym z dokładnie k cyframi po przecinku (bez
    zaokrąglania — kolejne cyfry odcinamy).
    Mnożenie przez 2: licznik = licznik * 2; jeżeli licznik ≥ mianownik,
    cyfra to 1 i odejmujemy mianownik, inaczej cyfra to 0.
    Przykład: ulamek_dwojkowo(3, 4, 4) → "0.1100",
              ulamek_dwojkowo(1, 10, 8) → "0.00011001".
    """
    wynik = "0."
    # TODO
    return wynik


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
        ("Zadanie 1 — na dziesiętny (Horner)", na_dziesietny, [
            (("1011", 2), 11), (("101101", 2), 45), (("FF", 16), 255),
            (("777", 8), 511), (("2027", 10), 2027), (("0", 2), 0), (("7EB", 16), 2027),
        ]),
        ("Zadanie 2 — z dziesiętnego", z_dziesietnego, [
            ((45, 2), "101101"), ((255, 16), "FF"), ((2027, 8), "3753"),
            ((0, 2), "0"), ((1, 2), "1"), ((100, 3), "10201"), ((2027, 16), "7EB"),
        ]),
        ("Zadanie 3 — między dowolnymi systemami", zamien, [
            (("777", 8, 16), "1FF"), (("11111111", 2, 10), "255"),
            (("ABC", 16, 2), "101010111100"), (("10201", 3, 5), "400"),
        ]),
        ("Zadanie 4 — dwójkowy → szesnastkowy przez grupowanie", dwojkowy_na_szesnastkowy, [
            (("101101101111",), "B6F"), (("11111",), "1F"), (("1",), "1"),
            (("11010110",), "D6"), (("100000000",), "100"),
        ]),
        ("Zadanie 5 — ułamek dwójkowo", ulamek_dwojkowo, [
            ((3, 4, 4), "0.1100"), ((1, 10, 8), "0.00011001"),
            ((1, 3, 6), "0.010101"), ((5, 8, 3), "0.101"),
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
