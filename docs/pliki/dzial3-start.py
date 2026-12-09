# -*- coding: utf-8 -*-
"""
Dział III. Algorytmy numeryczne · klasa 3TT — plik startowy do PRÓBY.
Otwórz go w Thonny albo w IDLE i uruchom klawiszem F5.

Na pracy klasowej dostaniesz plik zbudowany tak samo: te same nazwy
funkcji co w szkieletach z lekcji, inne dane. Ten plik służy do próby
na lekcji powtórkowej — wyniki, które powinien wypisać, są na stronie
„Wiesz, umiesz, zdasz — podsumowanie działu III”.

Funkcje oznaczone słowem TODO uzupełniasz sam — każda należy do jednego
polecenia (numer polecenia stoi przy funkcji). Funkcje opisane jako
„Gotowe” są gotowe: nie musisz ich zmieniać.

Na dole pliku jest blok, który wypisuje wszystkie wyniki. Funkcja jeszcze
nieuzupełniona wypisze None — to nie jest błąd pliku, tylko znak, że
czeka na ciebie. Błąd w jednej funkcji nie zatrzymuje pozostałych.
"""
import math
from decimal import Decimal


# ═══════════════════════════════════ ZADANIE 1. REPREZENTACJA LICZB
def rozwiniecie(licznik, mianownik):
    """Polecenie 1b. Rozwinięcie dwójkowe ułamka jako para (przedokres, okres).

    Zakładamy 0 < licznik < mianownik.
      3/4  = 0.11₂       →  ("11", "")      (skończone — okres pusty)
      1/3  = 0.(01)₂     →  ("", "01")
    Metoda mnożenia przez 2. Zapamiętuj w słowniku, przy której cyfrze
    pojawiła się każda reszta: gdy reszta się powtórzy, od tamtej cyfry
    zaczyna się okres; gdy spadnie do zera, rozwinięcie jest skończone.
    """
    return None  # TODO


def pojedyncza(x):
    """Polecenie 1c. Zapis liczby x (różnej od zera) w pojedynczej precyzji.

    Napis z trzema grupami bitów oddzielonymi spacją: znak (1),
    cecha (8, kod z nadmiarem 127), mantysa (23, bez wiodącej jedynki),
    np. pojedyncza(-6.75) == "1 10000001 10110000000000000000000".
    Dane są dobrane tak, że mantysy nie trzeba zaokrąglać. Nie używaj
    modułu struct.
    """
    return None  # TODO


def suma_cen(ceny):
    """Polecenie 1d. Dokładna suma cen podanych jako napisy.

    Wynik — napis z dwoma miejscami po przecinku, np. "20.00".
    Decimal tworzysz z NAPISU (Decimal("0.10")), a nie z liczby float.
    """
    return None  # TODO


# ═══════════════════════════════════ ZADANIE 2. BŁĘDY W OBLICZENIACH
def bledy(dokladna, przyblizona):
    """Polecenie 2a. Para (błąd bezwzględny, błąd względny).

      • bezwzględny = |dokładna − przybliżona|
      • względny    = bezwzględny / |dokładna|  (None, gdy dokładna == 0)
    """
    return None, None  # TODO


def pierwiastki_klasyczne(a, b, c):
    """Gotowe. Pierwiastki ax² + bx + c = 0 wzorami z podręcznika.

    Zwraca parę (x1, x2), w której |x1| ≤ |x2|. Zakładamy a ≠ 0, Δ ≥ 0.
    """
    d = math.sqrt(b * b - 4 * a * c)
    x1, x2 = (-b - d) / (2 * a), (-b + d) / (2 * a)
    return (x1, x2) if abs(x1) <= abs(x2) else (x2, x1)


def pierwiastki_stabilne(a, b, c):
    """Polecenie 2b. To samo równanie bez odejmowania bliskich liczb.

    Niech d = √Δ. Policz q = −(b + d) / 2, gdy b ≥ 0, albo
    q = −(b − d) / 2, gdy b < 0. Pierwiastki to q / a oraz c / q
    (wzory Viète'a). Zwróć parę (x1, x2), w której |x1| ≤ |x2|.
    """
    return None, None  # TODO


def wariancja_skrocona(dane):
    """Gotowe. Wzór skrócony: średnia kwadratów − kwadrat średniej."""
    n = len(dane)
    srednia = sum(dane) / n
    return sum(x * x for x in dane) / n - srednia * srednia


def wariancja_stabilna(dane):
    """Polecenie 2c. Wariancja POPULACJI (dzielenie przez n), dwa przebiegi.

    Przebieg 1: średnia. Przebieg 2: średnia z kwadratów odchyleń
    (x − średnia)² dla każdego x.
    """
    return None  # TODO


# ═══════════════════════════════════ ZADANIE 3. WARTOŚĆ WIELOMIANU
# Współczynniki od najwyższej potęgi: 3x³ − 2x + 5  →  [3, 0, -2, 5]
CYFRY = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"   # wartość cyfry = jej miejsce


def wartosc_naiwnie(wsp, x):
    """Polecenie 3a. Wartość wielomianu — algorytm naiwny.

    Dla każdego wyrazu a·xᵏ policz xᵏ od początku, mnożąc x przez siebie
    (bez ** i bez pow), potem pomnóż przez a. Zwróć sumę wyrazów.
    """
    return None  # TODO


def horner(wsp, x):
    """Polecenie 3a. Wartość wielomianu — schemat Hornera.

    Zacznij od najwyższego współczynnika; dla każdego następnego
    współczynnika a podstaw  wynik = wynik · x + a.
    """
    return None  # TODO


def na_dziesietny(napis, podstawa):
    """Polecenie 3b. Liczba w systemie o danej podstawie → dziesiętna.

    Schemat Hornera: cyfry to współczynniki, x to podstawa.
    Wartość cyfry: CYFRY.index(znak). Nie używaj int(napis, podstawa).
    """
    return None  # TODO


def potega(a, n):
    """Polecenie 3c. aⁿ szybkim potęgowaniem (n ≥ 1): para (wynik, liczba mnożeń).

    Bity wykładnika: bin(n)[2:]. Zaczynasz od a (pierwsza jedynka).
    Każdy kolejny bit: wynik do kwadratu (jedno mnożenie), a gdy bit
    to 1 — jeszcze razy a (drugie). Bez ** i bez pow.
    """
    return None, None  # TODO


# ═══════════════════════════════════ ZADANIE 4. METODY PRZYBLIŻONE
def bisekcja(f, a, b, eps):
    """Polecenie 4a. Miejsce zerowe ciągłej funkcji f w [a, b] metodą bisekcji.

    Gdy f(a) i f(b) mają ten sam znak, zwróć None. W przeciwnym razie
    dziel przedział na pół, zostawiając połowę, na której końcach f ma
    różne znaki, dopóki b − a > eps. Zwróć środek ostatniego przedziału.
    """
    return None  # TODO


def pierwiastek_bisekcja(a, eps):
    """Polecenie 4b. √a bisekcją (a ≥ 0): para (wynik, liczba połowień).

    Przedział [0, max(1, a)]. Środek s: gdy s·s < a — przesuń lewy
    koniec, inaczej prawy. Pętla dopóki hi − lo > eps; zwróć środek
    ostatniego przedziału.
    """
    return None, None  # TODO


def pierwiastek_newton(a, eps):
    """Polecenie 4c. √a metodą Newtona–Raphsona (Herona): para (wynik, liczba kroków).

    Start x = max(1, a). Krok: y = (x + a / x) / 2. Gdy |y − x| ≤ eps,
    zwróć y; w przeciwnym razie x = y.
    """
    return None, None  # TODO


# ═══════════════════════════════════ ZADANIE 5. FRAKTALE
def cantor(n):
    """Polecenie 5a. Zbiór Cantora stopnia n jako lista n + 1 napisów.

    Stopień 0 to ["#"]. Pierwszy wiersz stopnia n to 3 ** n znaków '#';
    dalsze wiersze powstają z wierszy stopnia n − 1: w + odstępy + w.
        cantor(1) → ["###", "# #"]
    Napisz to rekurencyjnie.
    """
    return None  # TODO


def boki_kocha(n):
    """Polecenie 5b. Liczba boków płatka Kocha stopnia n (stopień 0 — trójkąt).

    Każdy bok zamienia się w 4 boki. Napisz to rekurencyjnie.
    """
    return None  # TODO


def dywan(n):
    """Polecenie 5c. Dywan Sierpińskiego stopnia n jako lista 3 ** n napisów.

    Stopień 0 to ["#"]. Stopień n to 3 × 3 kopie dywanu stopnia n − 1,
    środkowa kopia pusta (same odstępy).
        dywan(1) → ["###", "# #", "###"]
    """
    return None  # TODO


WIERZCHOLKI = [(0, 0), (1, 0), (0.5, 1)]


def ifs_krok(punkt, nr):
    """Polecenie 5d. Jeden krok gry w chaos dla trójkąta Sierpińskiego.

    Zwróć środek odcinka między punktem (x, y) a wierzchołkiem
    WIERZCHOLKI[nr], jako parę (x, y).
        ifs_krok((0, 0), 1) → (0.5, 0.0)
    """
    return None  # TODO


# ═══════════════════════════════════ WYNIKI — uruchom F5
def pokaz(opis, funkcja):
    """Wypisuje wynik jednego polecenia; błąd w jednym nie zatrzymuje reszty."""
    try:
        print(opis, funkcja())
    except Exception as blad:
        print(opis, "BŁĄD:", type(blad).__name__, blad)


def zaokr(para, miejsca=6):
    """Zaokrągla liczby float w parze/krotce; inne wartości zostawia."""
    if para is None:
        return None
    return tuple(round(x, miejsca) if isinstance(x, float) else x for x in para)


def ile_krzyzykow(wiersze):
    """Liczba znaków '#' we wszystkich wierszach (None, gdy wierszy brak)."""
    return None if wiersze is None else sum(w.count("#") for w in wiersze)


if __name__ == "__main__":
    pokaz("1b) rozwinięcie 3/10:", lambda: rozwiniecie(3, 10))
    pokaz("1b) rozwinięcie 5/12:", lambda: rozwiniecie(5, 12))
    pokaz("1c) pojedyncza(-10.25):", lambda: pojedyncza(-10.25))
    pokaz("1d) float:  ", lambda: 0.10 + 0.20 + 0.30)
    pokaz("1d) Decimal:", lambda: suma_cen(["0.10", "0.20", "0.30"]))

    pokaz("2a) błędy π ≈ 3.14:", lambda: zaokr(bledy(math.pi, 3.14)))
    pokaz("2b) klasycznie · 10⁸:",
          lambda: round(pierwiastki_klasyczne(1, -1e8, 1)[0] * 1e8, 6))
    pokaz("2b) stabilnie  · 10⁸:",
          lambda: round(pierwiastki_stabilne(1, -1e8, 1)[0] * 1e8, 6))
    dane = [1e9 + 1, 1e9 + 2, 1e9 + 3, 1e9 + 4]
    pokaz("2c) wariancja skrócona:", lambda: wariancja_skrocona(dane))
    pokaz("2c) wariancja stabilna:", lambda: wariancja_stabilna(dane))

    pokaz("3a) naiwnie   3x³ − 2x + 5 dla x = 2:", lambda: wartosc_naiwnie([3, 0, -2, 5], 2))
    pokaz("3a) Hornerem  3x³ − 2x + 5 dla x = 2:", lambda: horner([3, 0, -2, 5], 2))
    pokaz("3b) 1A7 (16) =", lambda: na_dziesietny("1A7", 16))
    pokaz("3b) 2101 (3) =", lambda: na_dziesietny("2101", 3))
    pokaz("3c) 2²⁰ i liczba mnożeń:", lambda: potega(2, 20))

    pokaz("4a) zero x³ − 2x − 5 w [2, 3]:",
          lambda: round(bisekcja(lambda x: x ** 3 - 2 * x - 5, 2, 3, 1e-6), 5))
    pokaz("4b) √10 bisekcją:", lambda: zaokr(pierwiastek_bisekcja(10, 1e-9)))
    pokaz("4c) √10 Newtonem:", lambda: zaokr(pierwiastek_newton(10, 1e-9)))

    pokaz("5a) Cantor stopnia 2:", lambda: cantor(2))
    pokaz("5b) boki płatka Kocha stopnia 4:", lambda: boki_kocha(4))
    pokaz("5c) znaków # w dywanie stopnia 3:", lambda: ile_krzyzykow(dywan(3)))
    pokaz("5d) ifs_krok((0.2, 0.6), 2):", lambda: zaokr(ifs_krok((0.2, 0.6), 2)))
