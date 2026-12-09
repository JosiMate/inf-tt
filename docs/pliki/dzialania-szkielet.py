# -*- coding: utf-8 -*-
"""
Działania na liczbach w systemach innych niż dziesiętny — szkielet.
Klasa 1, informatyka w zakresie rozszerzonym, PCEiKZ Szczucin.

Uzupełnij funkcje oznaczone słowem TODO, a potem uruchom ten plik.
Testy na dole sprawdzą twoje rozwiązanie i wypiszą, co przechodzi,
a co nie. Nie zmieniaj treści testów — zmieniaj funkcje.

Liczby są NAPISAMI cyfr w systemie o podstawie p (2 ≤ p ≤ 16).
Licz pisemnie, cyfra po cyfrze — NIE zamieniaj całych liczb na
dziesiętne (int(napis, p) i podobne są zabronione w zadaniach 1–3).
Wynik nie ma zer wiodących; zero zapisujemy jako "0".
"""

CYFRY = "0123456789ABCDEF"


def bez_zer_wiodacych(napis):
    """Gotowe: usuwa zera z początku napisu, z "000" robi "0"."""
    napis = napis.lstrip("0")
    return napis if napis else "0"


# ─────────────────────────────────────────────────────── ZADANIE 1
def dodaj(a, b, p):
    """Dodawanie pisemne w systemie o podstawie p.
    Wyrównaj długości zerami z lewej. Idź od prawej:
        suma = cyfra_a + cyfra_b + przeniesienie
        cyfra wyniku = suma % p, przeniesienie = suma // p
    Po pętli dopisz przeniesienie, jeżeli zostało.
    dodaj("1011", "111", 2) → "10010".
    """
    wynik = ""
    # TODO
    return wynik


# ─────────────────────────────────────────────────────── ZADANIE 2
def odejmij(a, b, p):
    """Odejmowanie pisemne a − b w systemie o podstawie p, a ≥ b.
    Idź od prawej:
        roznica = cyfra_a − cyfra_b − pozyczka
        jeżeli roznica < 0: roznica += p, pozyczka = 1, inaczej pozyczka = 0
    odejmij("10010", "111", 2) → "1011".
    """
    wynik = ""
    # TODO
    return wynik


# ─────────────────────────────────────────────────────── ZADANIE 3
def pomnoz_dwojkowo(a, b):
    """Mnożenie liczb dwójkowych przesuwaniem i dodawaniem.
    Dla każdej jedynki w b (licząc od prawej, na pozycji k) dodaj do
    wyniku a przesunięte o k miejsc, czyli a + "0" * k.
    Użyj swojej funkcji dodaj(…, 2).
    pomnoz_dwojkowo("1011", "101") → "110111".
    """
    wynik = "0"
    # TODO
    return wynik


# ─────────────────────────────────── ZADANIE 4 (na ocenę wyższą)
def na_u2(n, bity):
    """Zapis liczby całkowitej n w kodzie uzupełnień do dwóch (U2)
    na podanej liczbie bitów — z zerami wiodącymi, dokładnie `bity` znaków.
    Dla n ≥ 0: zwykły zapis dwójkowy uzupełniony zerami.
    Dla n < 0: zapis dwójkowy liczby 2**bity + n.
    Gdy n nie mieści się w zakresie od −2**(bity−1) do 2**(bity−1) − 1,
    zwróć None. Tu WOLNO użyć format(liczba, "b").
    na_u2(-5, 8) → "11111011".
    """
    return ""  # TODO


def z_u2(napis):
    """Odwrotnie: wartość liczby zapisanej w U2. Najstarszy (pierwszy)
    bit ma wagę UJEMNĄ: −2**(len(napis) − 1), pozostałe — zwykłe wagi.
    z_u2("11111011") → -5.
    """
    return 0  # TODO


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
        ("Zadanie 1 — dodawanie pisemne", dodaj, [
            (("1011", "111", 2), "10010"), (("1", "1", 2), "10"), (("0", "0", 2), "0"),
            (("11111111", "1", 2), "100000000"), (("7EB", "1F", 16), "80A"),
            (("FF", "FF", 16), "1FE"), (("777", "1", 8), "1000"), (("2027", "73", 10), "2100"),
        ]),
        ("Zadanie 2 — odejmowanie pisemne", odejmij, [
            (("10010", "111", 2), "1011"), (("1000", "1", 2), "111"), (("101", "101", 2), "0"),
            (("100", "1", 16), "FF"), (("1000", "1", 8), "777"), (("2100", "73", 10), "2027"),
        ]),
        ("Zadanie 3 — mnożenie dwójkowe", pomnoz_dwojkowo, [
            (("1011", "101"), "110111"), (("1", "1"), "1"), (("111", "0"), "0"),
            (("1111", "1111"), "11100001"), (("101", "1000"), "101000"),
        ]),
        ("Zadanie 4 — zapis w U2", na_u2, [
            ((-5, 8), "11111011"), ((5, 8), "00000101"), ((-128, 8), "10000000"),
            ((127, 8), "01111111"), ((-1, 4), "1111"), ((128, 8), None), ((-9, 4), None),
        ]),
        ("Zadanie 4 — odczyt z U2", z_u2, [
            (("11111011",), -5), (("0101",), 5), (("1000",), -8), (("10000000",), -128), (("1",), -1),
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
