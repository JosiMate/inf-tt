# -*- coding: utf-8 -*-
"""
Reprezentacja liczb rzeczywistych w komputerze — szkielet do ćwiczeń.
Klasa 3, informatyka w zakresie rozszerzonym, PCEiKZ Szczucin.

Uzupełnij funkcje oznaczone słowem TODO, a potem uruchom ten plik.
Testy na dole sprawdzą twoje rozwiązanie i wypiszą, co przechodzi,
a co nie. Nie zmieniaj treści testów — zmieniaj funkcje.

Ułamki podajemy jako parę liczb całkowitych (licznik, mianownik), a nie
jako float — float sam jest już przybliżeniem, więc liczenie na nim cyfr
rozwinięcia dałoby błędne wyniki już po kilkunastu cyfrach.
"""
import struct
from decimal import Decimal


# ─────────────────────────────────────────────────────── ZADANIE 1
def dwojkowo(licznik, mianownik, cyfr):
    """Pierwsze `cyfr` cyfr rozwinięcia dwójkowego ułamka licznik/mianownik.

    Zakładamy 0 <= licznik < mianownik. Wynik to napis "0." i dokładnie
    `cyfr` cyfr, np. dwojkowo(5, 8, 6) == "0.101000".

    Metoda mnożenia przez 2: pomnóż licznik przez 2; jeśli wynik jest
    >= mianownik, kolejna cyfra to 1 i odejmujesz mianownik, inaczej 0.
    """
    # TODO
    return None


# ─────────────────────────────────────────────────────── ZADANIE 2
def rozwiniecie(licznik, mianownik):
    """Rozwinięcie dwójkowe ułamka jako para (przedokres, okres).

    1/10 = 0.0(0011)₂  →  ("0", "0011")
    3/4  = 0.11₂       →  ("11", "")        (skończone — okres pusty)
    1/3  = 0.(01)₂     →  ("", "01")

    Zapamiętuj w słowniku, przy której cyfrze pojawiła się każda reszta.
    Gdy reszta się powtórzy, od tamtej cyfry zaczyna się okres. Gdy reszta
    spadnie do zera, rozwinięcie jest skończone.
    """
    # TODO
    return None


# ─────────────────────────────────────────────────────── ZADANIE 3
def skonczone(licznik, mianownik):
    """True, gdy ułamek ma SKOŃCZONE rozwinięcie dwójkowe.

    Najpierw skróć ułamek (math.gcd), potem sprawdź, czy mianownik
    jest potęgą dwójki. Nie licz cyfr rozwinięcia.
    """
    # TODO
    return None


# ─────────────────────────────────────────────────────── ZADANIE 4
def normalizuj(zapis):
    """Postać znormalizowana liczby dodatniej zapisanej dwójkowo.

    Zwraca parę (mantysa, cecha), gdzie mantysa ma postać "1.xxx"
    (bez zbędnych zer na końcu; sama jedynka to "1"), a liczba jest
    równa mantysa · 2^cecha.

    normalizuj("110.11")   == ("1.1011", 2)
    normalizuj("0.000101") == ("1.01", -4)

    Wskazówka: usuń kropkę, znajdź pierwszą jedynkę. Cecha mówi, o ile
    miejsc przesunąłeś przecinek.
    """
    # TODO
    return None


# ─────────────────────────────────────────────────────── ZADANIE 5
def pojedyncza(x):
    """Zapis liczby x (różnej od zera) w formacie pojedynczej precyzji.

    Napis z trzema grupami bitów oddzielonymi spacją:
    znak (1) cecha (8, kod z nadmiarem 127) mantysa (23, bez wiodącej 1),
    np. pojedyncza(-6.75) == "1 10000001 10110000000000000000000".

    Testy używają tylko liczb, które w tym formacie da się zapisać
    dokładnie, więc mantysy nie trzeba zaokrąglać — wystarczy 23 razy
    mnożyć część ułamkową przez 2. Nie używaj modułu struct — ma tego
    nie robić za ciebie (porównasz się z nim w ćwiczeniu 4).
    """
    # TODO
    return None


# ─────────────────────────────────────────────────────── ZADANIE 6
def z_pojedynczej(bity):
    """Odwrotność zadania 5: wartość liczby zapisanej w pojedynczej precyzji.

    bity — napis jak w zadaniu 5 (spacje można usunąć).
    wartość = (−1)^znak · (1 + mantysa / 2^23) · 2^(cecha − 127)
    """
    # TODO
    return None


# ─────────────────────────────────────────────────────── ZADANIE 7
def suma_cen(ceny):
    """Dokładna suma cen podanych jako napisy, np. ["19.99", "0.01"].

    Wynik — napis z dwoma miejscami po przecinku: "20.00".
    Policz to tak, żeby wynik był dokładny: Decimal z NAPISU
    (Decimal("0.10")), a nie z liczby float.
    """
    # TODO
    return None


# ═══════════════════════════════════════════════════════ GOTOWE
def bity_struct(x):
    """Te same trzy grupy bitów co w zadaniu 5, policzone modułem struct."""
    b = format(int(struct.pack(">f", x).hex(), 16), "032b")
    return f"{b[0]} {b[1:9]} {b[9:]}"


# ═══════════════════════════════════════════════════════ TESTY
TESTY_DWOJKOWO = [((5, 8, 6), "0.101000"), ((1, 10, 8), "0.00011001"),
                  ((13, 16, 4), "0.1101"), ((1, 3, 6), "0.010101"), ((0, 7, 3), "0.000")]
TESTY_ROZWINIECIA = [((1, 10), ("0", "0011")), ((3, 4), ("11", "")), ((1, 3), ("", "01")),
                     ((5, 12), ("01", "10")), ((7, 10), ("1", "0110")), ((3, 20), ("00", "1001")),
                     ((2, 7), ("", "010"))]
TESTY_SKONCZONE = [((3, 8), True), ((1, 5), False), ((7, 16), True), ((2, 6), False),
                   ((3, 12), True), ((9, 20), False), ((5, 1024), True)]
TESTY_NORMALIZACJI = [("110.11", ("1.1011", 2)), ("0.000101", ("1.01", -4)), ("1", ("1", 0)),
                      ("101", ("1.01", 2)), ("0.1", ("1", -1)), ("1101.0100", ("1.10101", 3))]
TESTY_POJEDYNCZEJ = [6.75, -6.75, 0.15625, 1.0, -0.375, 13.25, 2.5, 1024.0]
TESTY_Z_POJEDYNCZEJ = [("0 01111011 10011001100110011001101", 0.10000000149011612),
                       ("1 10000001 10110000000000000000000", -6.75),
                       ("0 10000000 01000000000000000000000", 2.5),
                       ("0 01111111 00000000000000000000000", 1.0)]
TESTY_CEN = [(["0.10", "0.20"], "0.30"), (["19.99"] * 3, "59.97"), (["0.10"] * 10, "1.00"),
             (["1.15", "2.30", "0.05"], "3.50"), (["0.01"] * 1000, "10.00")]


def _sprawdz(nazwa, funkcja, testy, gwiazdka=False):
    print(f"\n{nazwa}{' (na ocenę wyższą)' if gwiazdka else ''}")
    ok_razem = 0
    for wejscie, oczekiwane in testy:
        args = wejscie if isinstance(wejscie, tuple) else (wejscie,)
        try:
            wynik = funkcja(*args)
            ok = wynik == oczekiwane
        except Exception as blad:
            wynik, ok = f"błąd: {blad!r}", False
        opis = ", ".join(repr(a) if not isinstance(a, list) or len(a) < 4 else f"[{a[0]!r}, … ×{len(a)}]" for a in args)
        print(f"  {'OK  ' if ok else 'ŹLE '} {funkcja.__name__}({opis}) = {wynik!r}"
              + ("" if ok else f"   (oczekiwane {oczekiwane!r})"))
        ok_razem += ok
    return ok_razem


def sprawdz():
    zaliczone = 0
    zaliczone += _sprawdz("Zadanie 1 — cyfry rozwinięcia dwójkowego", dwojkowo, TESTY_DWOJKOWO)
    zaliczone += _sprawdz("Zadanie 2 — przedokres i okres", rozwiniecie, TESTY_ROZWINIECIA)
    zaliczone += _sprawdz("Zadanie 3 — skończone czy okresowe", skonczone, TESTY_SKONCZONE)
    zaliczone += _sprawdz("Zadanie 4 — postać znormalizowana", normalizuj, TESTY_NORMALIZACJI)
    zaliczone += _sprawdz("Zadanie 5 — pojedyncza precyzja", pojedyncza,
                          [(x, bity_struct(x)) for x in TESTY_POJEDYNCZEJ], True)
    zaliczone += _sprawdz("Zadanie 6 — wartość z bitów", z_pojedynczej, TESTY_Z_POJEDYNCZEJ, True)
    zaliczone += _sprawdz("Zadanie 7 — dokładna suma cen", suma_cen, TESTY_CEN)
    wszystkie = (len(TESTY_DWOJKOWO) + len(TESTY_ROZWINIECIA) + len(TESTY_SKONCZONE) + len(TESTY_NORMALIZACJI)
                 + len(TESTY_POJEDYNCZEJ) + len(TESTY_Z_POJEDYNCZEJ) + len(TESTY_CEN))
    print(f"\nZaliczone: {zaliczone} z {wszystkie}")
    if zaliczone == wszystkie:
        print("Wszystko działa. Zajrzyj do ćwiczenia 6 — pętli, która nie chce się skończyć.")


if __name__ == "__main__":
    sprawdz()
