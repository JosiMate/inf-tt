# -*- coding: utf-8 -*-
"""
Metody obliczeń przybliżonych — szkielet do ćwiczeń.
Klasa 3, informatyka w zakresie rozszerzonym, PCEiKZ Szczucin.

Uzupełnij funkcje oznaczone słowem TODO, a potem uruchom ten plik.
Testy na dole sprawdzą twoje rozwiązanie i wypiszą, co przechodzi,
a co nie. Nie zmieniaj treści testów — zmieniaj funkcje.

Wszystkie metody szukają wyniku z dokładnością eps: zatrzymują się,
gdy dalsze kroki zmieniłyby wynik o mniej niż eps. Nie podawaj eps
mniejszego niż ok. 1e-12 — liczby float mają skończoną precyzję
i pętla z eps = 1e-20 nigdy by się nie skończyła.
"""

# ─────────────────────────────────────────────────────── ZADANIE 1
def bisekcja(f, a, b, eps):
    """Miejsce zerowe funkcji f w przedziale [a, b] metodą bisekcji.

    Zakładamy, że f jest ciągła. Jeśli f(a) i f(b) mają ten sam znak
    (nie ma gwarancji miejsca zerowego), zwróć None. W przeciwnym razie
    dziel przedział na pół, zostawiając tę połowę, na której końcach f
    ma różne znaki, dopóki b − a > eps. Zwróć środek ostatniego przedziału.
    Funkcja może być rosnąca albo malejąca.
    """
    return 'TODO'  # zamień na własny kod


# ─────────────────────────────────────────────────────── ZADANIE 2
def pierwiastek_bisekcja(a, eps):
    """√a bisekcją (a ≥ 0). Zwróć parę (wynik, liczba połowień).

    Szukasz zera funkcji x² − a w przedziale [0, max(1, a)] — dla a < 1
    pierwiastek jest większy od a, więc górny koniec nie może być równy a.
    Przy każdym kroku sprawdź środek s: jeśli s·s < a, pierwiastek leży
    na prawo od s (przesuń lewy koniec), w przeciwnym razie na lewo.
    Liczba połowień to liczba przebiegów pętli (dopóki hi − lo > eps).
    Zwróć środek ostatniego przedziału.
    """
    return None, None  # TODO


# ─────────────────────────────────────────────────────── ZADANIE 3
def pierwiastek_newton(a, eps):
    """√a metodą Newtona–Raphsona, czyli wzorem Herona (a > 0).

    Zwróć parę (wynik, liczba kroków). Zacznij od x = max(1, a). W każdym
    kroku nowe przybliżenie to średnia arytmetyczna x i a / x:
        y = (x + a / x) / 2
    Policz krok, a gdy |y − x| ≤ eps, zwróć y. W przeciwnym razie x = y.
    """
    return None, None  # TODO


# ─────────────────────────────────────────────────────── ZADANIE 4
def pierwiastek3(a, eps):
    """∛a metodą Newtona (a > 0) — zmienione warunki.

    Szukasz zera funkcji f(x) = x³ − a, więc f′(x) = 3x². Krok Newtona
        y = x − f(x) / f′(x)
    upraszcza się do  y = (2x + a / x²) / 3.  Zacznij od x = max(1, a),
    kończ, gdy |y − x| ≤ eps. Zwróć sam wynik.
    """
    return 'TODO'  # zamień na własny kod


# ─────────────────────────────────────────────────────── ZADANIE 5
def newton(f, df, x0, eps, maks):
    """Metoda Newtona dla dowolnej funkcji f z pochodną df.

    Zaczynasz od x0. W każdym kroku  y = x − f(x) / df(x).  Zwróć y, gdy
    |y − x| ≤ eps. Zwróć None, gdy metoda zawodzi:
      • pochodna w bieżącym punkcie jest równa 0 (nie da się dzielić),
      • po maks krokach nadal nie osiągnięto eps (rozbieżność, cykl).
    """
    return 'TODO'  # zamień na własny kod


# ═══════════════════════════════════════════════════════ TESTY
import math


def _r(x):
    """Zaokrągla wynik do 6 miejsc (None zostaje None)."""
    return None if x is None else round(x, 6)


def _test(opis, funkcja, oczekiwane):
    """Wywołuje funkcję bez argumentów (lambda) i porównuje wynik."""
    try:
        wynik = funkcja()
        ok = wynik == oczekiwane
    except Exception as blad:
        wynik, ok = f"błąd: {blad}", False
    print(f"  {'OK  ' if ok else 'ŹLE '} {opis:40s} → {wynik}   (oczekiwane {oczekiwane})")
    return ok


def sprawdz():
    z, w = 0, 0

    def licz(ok):
        nonlocal z, w
        z, w = z + ok, w + 1

    print("Zadanie 1 — bisekcja (wynik zaokrąglony)")
    licz(_test("x³ − x − 2 na [1, 2]",
               lambda: round(bisekcja(lambda x: x ** 3 - x - 2, 1, 2, 1e-9), 4), 1.5214))
    licz(_test("x² − 2 na [0, 2]",
               lambda: round(bisekcja(lambda x: x * x - 2, 0, 2, 1e-9), 4), 1.4142))
    licz(_test("2x − 1 na [0, 5]",
               lambda: _r(bisekcja(lambda x: 2 * x - 1, 0, 5, 1e-9)), 0.5))
    licz(_test("4 − x² na [0, 5] (malejąca)",
               lambda: _r(bisekcja(lambda x: 4 - x * x, 0, 5, 1e-9)), 2.0))
    licz(_test("x² + 1 na [0, 1] (brak zera)",
               lambda: bisekcja(lambda x: x * x + 1, 0, 1, 1e-9), None))

    print("\nZadanie 2 — √ bisekcją (wynik, połowienia)")
    for a, oczek in [(2, (1.414214, 31)), (0.25, (0.5, 30)), (100, (10.0, 37)),
                     (0, (0.0, 30))]:
        licz(_test(f"pierwiastek_bisekcja({a}, 1e-9)",
                   lambda: (lambda r: (_r(r[0]), r[1]))(pierwiastek_bisekcja(a, 1e-9)), oczek))

    print("\nZadanie 3 — √ metodą Newtona (wynik, kroki)")
    for a, oczek in [(2, (1.414214, 5)), (0.25, (0.5, 6)), (100, (10.0, 8)),
                     (1e6, (1000.0, 15))]:
        licz(_test(f"pierwiastek_newton({a}, 1e-9)",
                   lambda: (lambda r: (_r(r[0]), r[1]))(pierwiastek_newton(a, 1e-9)), oczek))
    licz(_test("Newton ma mniej kroków niż bisekcja (a = 2)",
               lambda: pierwiastek_newton(2, 1e-9)[1] < pierwiastek_bisekcja(2, 1e-9)[1], True))

    print("\nZadanie 4 — ∛a metodą Newtona")
    for a, oczek in [(27, 3.0), (2, 1.259921), (0.001, 0.1), (1000000, 100.0)]:
        licz(_test(f"pierwiastek3({a}, 1e-12)", lambda: _r(pierwiastek3(a, 1e-12)), oczek))

    print("\nZadanie 5 — newton(f, df, x0, eps, maks)")
    licz(_test("x² − 2, x0 = 1",
               lambda: _r(newton(lambda x: x * x - 2, lambda x: 2 * x, 1, 1e-12, 50)), 1.414214))
    licz(_test("arctg x, x0 = 0,5 (zbieżny do 0)",
               lambda: _r(newton(math.atan, lambda x: 1 / (1 + x * x), 0.5, 1e-12, 50)), 0.0))
    licz(_test("arctg x, x0 = 1,5 (rozbieżny)",
               lambda: newton(math.atan, lambda x: 1 / (1 + x * x), 1.5, 1e-12, 50), None))
    licz(_test("x³ − 2x + 2, x0 = 0 (cykl 0 → 1 → 0)",
               lambda: newton(lambda x: x ** 3 - 2 * x + 2, lambda x: 3 * x * x - 2, 0, 1e-12, 50), None))
    licz(_test("x² − 4, x0 = 0 (pochodna równa 0)",
               lambda: newton(lambda x: x * x - 4, lambda x: 2 * x, 0, 1e-12, 50), None))
    licz(_test("cos x − x, x0 = 1",
               lambda: _r(newton(lambda x: math.cos(x) - x, lambda x: -math.sin(x) - 1, 1, 1e-12, 50)), 0.739085))

    print(f"\nZaliczone: {z} z {w}")
    if z == w:
        print("Wszystko działa. Przepisz wyniki i odpowiedzi do karty pracy.")


if __name__ == "__main__":
    sprawdz()
