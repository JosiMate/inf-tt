# -*- coding: utf-8 -*-
"""
Błędy w obliczeniach — szkielet do ćwiczeń.
Klasa 3, informatyka w zakresie rozszerzonym, PCEiKZ Szczucin.

Uzupełnij funkcje oznaczone słowem TODO, a potem uruchom ten plik.
Testy na dole sprawdzą twoje rozwiązanie i wypiszą, co przechodzi,
a co nie. Nie zmieniaj treści testów — zmieniaj funkcje.

Liczby zmiennoprzecinkowe testy porównują po zaokrągleniu (round),
więc nie musisz trafiać w ostatnią cyfrę.
"""
import math


# ─────────────────────────────────────────────────────── ZADANIE 1
def bledy(dokladna, przyblizona):
    """Błąd bezwzględny i względny przybliżenia.

    Zwróć parę (bezwzględny, względny):
      • bezwzględny = |dokładna − przybliżona|
      • względny    = bezwzględny / |dokładna|
    Gdy dokładna == 0, błędu względnego nie da się obliczyć — zwróć
    w jego miejsce None.
    """
    return None, None  # TODO


# ─────────────────────────────────────────────────────── ZADANIE 2
def pierwiastki_klasyczne(a, b, c):
    """Równanie ax² + bx + c = 0 wzorami z podręcznika.

    Zakładamy a ≠ 0 i Δ ≥ 0. Policz Δ = b² − 4ac, potem
    x = (−b − √Δ) / 2a oraz x = (−b + √Δ) / 2a — dokładnie tak,
    bez żadnych poprawek. Zwróć parę (x1, x2), w której |x1| ≤ |x2|.
    """
    return None, None  # TODO


def pierwiastki_stabilne(a, b, c):
    """To samo równanie, ale bez odejmowania bliskich liczb.

    Zakładamy a ≠ 0 i Δ ≥ 0. Niech d = √Δ. Policz
        q = −(b + d) / 2   gdy b ≥ 0,   q = −(b − d) / 2   gdy b < 0
    (znak przy d zgodny ze znakiem b — wtedy b i d się dodają, nie
    odejmują). Pierwiastki to  q / a  oraz  c / q  (wzory Viète'a).
    Zwróć parę (x1, x2), w której |x1| ≤ |x2|.
    """
    return None, None  # TODO


# ─────────────────────────────────────────────────────── ZADANIE 3
def e_z_szeregu(eps):
    """Liczba e jako suma szeregu 1/0! + 1/1! + 1/2! + …

    Dodawaj kolejne wyrazy 1/k! (k = 0, 1, 2, …) dopóki wyraz 1/k!
    jest NIE MNIEJSZY niż eps; pierwszego wyrazu mniejszego niż eps
    już nie dodawaj. Zwróć parę (suma, liczba dodanych wyrazów).
    Odrzucony ogon szeregu to właśnie błąd obcięcia.
    """
    return None, None  # TODO


# ─────────────────────────────────────────────────────── ZADANIE 4
def roznica_pierwiastkow(x):
    """Wartość √(x + 1) − √x dla x > 0.

    Ta wersja działa dobrze dla małych x, ale dla dużych (np. 1e15)
    gubi prawie wszystkie cyfry znaczące. Popraw ją tak, żeby nie
    odejmowała bliskich liczb — przekształć wyrażenie algebraicznie.
    """
    return math.sqrt(x + 1) - math.sqrt(x)  # TODO: popraw


# ─────────────────────────────────────────────────────── ZADANIE 5
def wariancja_skrocona(dane):
    """GOTOWA — nie zmieniaj. Wzór skrócony: średnia kwadratów − kwadrat średniej."""
    n = len(dane)
    srednia = sum(dane) / n
    return sum(x * x for x in dane) / n - srednia * srednia


def wariancja_stabilna(dane):
    """Wariancja POPULACJI (dzielenie przez n) algorytmem dwuprzebiegowym.

    Przebieg 1: policz średnią. Przebieg 2: policz średnią z kwadratów
    odchyleń od niej, czyli (x − średnia)² dla każdego x.
    """
    return None  # TODO


# ═══════════════════════════════════════════════════════ TESTY
def _r(wartosc, miejsca):
    """round, który nie wywraca się na None i krotkach."""
    if wartosc is None:
        return None
    if isinstance(wartosc, tuple):
        return tuple(_r(w, miejsca) for w in wartosc)
    return round(wartosc, miejsca)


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

    print("Zadanie 1 — błąd bezwzględny i względny")
    for dok, prz, oczek in [(2, 1.9, (0.1, 0.05)), (100, 101, (1.0, 0.01)),
                            (-4, -4.2, (0.2, 0.05)), (math.pi, 3.14, (0.001593, 0.000507)),
                            (0, 0.5, (0.5, None))]:
        licz(_test(f"bledy({dok:.6g}, {prz})",lambda: _r(bledy(dok, prz), 6), oczek))

    print("\nZadanie 2 — równanie kwadratowe")
    licz(_test("klasyczne(1, −5, 6)", lambda: _r(pierwiastki_klasyczne(1, -5, 6), 6), (2.0, 3.0)))
    licz(_test("stabilne(1, −5, 6)", lambda: _r(pierwiastki_stabilne(1, -5, 6), 6), (2.0, 3.0)))
    licz(_test("stabilne(2, −3, 1)", lambda: _r(pierwiastki_stabilne(2, -3, 1), 6), (0.5, 1.0)))
    # Wzór klasyczny dla b = 1e8 gubi cyfry: zamiast −1e-8 wychodzi około −0,75e-8.
    licz(_test("klasyczne(1, 1e8, 1)·1e8", lambda: _r(pierwiastki_klasyczne(1, 1e8, 1)[0] * 1e8, 2), -0.75))
    licz(_test("stabilne(1, 1e8, 1)·1e8", lambda: _r(pierwiastki_stabilne(1, 1e8, 1)[0] * 1e8, 6), -1.0))
    licz(_test("stabilne(1, −1e8, 1)·1e8", lambda: _r(pierwiastki_stabilne(1, -1e8, 1)[0] * 1e8, 6), 1.0))
    licz(_test("stabilne(1, 1e8, 1)[1]", lambda: _r(pierwiastki_stabilne(1, 1e8, 1)[1], 3), -100000000.0))

    print("\nZadanie 3 — liczba e z szeregu (błąd obcięcia)")
    for eps, oczek in [(1e-3, (2.7180555556, 7)), (1e-6, (2.7182815256, 10)),
                       (1e-10, (2.7182818284, 14))]:
        licz(_test(f"e_z_szeregu({eps})", lambda: _r(e_z_szeregu(eps), 10), oczek))

    print("\nZadanie 4 — różnica pierwiastków")
    # wynik mnożymy przez skalę, żeby po zaokrągleniu zostało kilka cyfr znaczących
    for x, skala, oczek in [(1, 1, 0.414214), (100, 1, 0.049876),
                            (1e12, 1e6, 0.5), (1e15, 1e8, 1.581139)]:
        licz(_test(f"roznica({x:g}) · {skala:g}", lambda: _r(roznica_pierwiastkow(x) * skala, 6), oczek))

    print("\nZadanie 5 — wariancja")
    for dane, oczek in [([1e9 + 4, 1e9 + 7, 1e9 + 13, 1e9 + 16], 22.5),
                        ([2, 4, 4, 4, 5, 5, 7, 9], 4.0),
                        ([1, 2, 3, 4], 1.25),
                        ([5], 0.0)]:
        licz(_test(f"wariancja_stabilna({dane[0]:g}…)", lambda: _r(wariancja_stabilna(dane), 6), oczek))
    print("  Dla porównania wzór skrócony dla pierwszego zestawu daje:",
          wariancja_skrocona([1e9 + 4, 1e9 + 7, 1e9 + 13, 1e9 + 16]), "(powinno być 22.5)")

    print(f"\nZaliczone: {z} z {w}")
    if z == w:
        print("Wszystko działa. Przepisz wyniki i odpowiedzi do karty pracy.")


if __name__ == "__main__":
    sprawdz()
