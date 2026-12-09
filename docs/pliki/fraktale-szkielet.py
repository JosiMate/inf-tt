# -*- coding: utf-8 -*-
"""
Fraktale — szkielet do ćwiczeń.
Klasa 3, informatyka w zakresie rozszerzonym, PCEiKZ Szczucin.

Uzupełnij funkcje oznaczone słowem TODO, a potem uruchom ten plik.
Testy na dole sprawdzą twoje rozwiązanie i wypiszą, co przechodzi,
a co nie. Nie zmieniaj treści testów — zmieniaj funkcje.

Funkcje rysujące (zadania 3, 4 i 6) dostają żółwia t jako pierwszy
argument: t.forward(d), t.left(kąt), t.right(kąt), t.back(d).
Testy podstawiają za niego „żółwia liczącego”, który nic nie rysuje,
tylko liczy odcinki i pilnuje, gdzie stoi. Rysunek zobaczysz, gdy
na samym dole zmienisz RYSUJ = False na RYSUJ = True.
"""

# ─────────────────────────────────────────────────────── ZADANIE 1
def cantor(n):
    """Zbiór Cantora stopnia n jako lista napisów (n + 1 wierszy).

    Każdy wiersz ma szerokość 3 ** n. Pierwszy wiersz to same znaki '#'.
    Kolejne wiersze powstają z wierszy zbioru stopnia n − 1: każdy taki
    wiersz w zapisujesz jako  w + odstępy + w  (odstępów tyle, ile znaków
    ma w). Stopień 0 to ["#"].
        cantor(1) → ["###", "# #"]
    """
    return 'TODO'  # zamień na własny kod


# ─────────────────────────────────────────────────────── ZADANIE 2
def boki_kocha(n):
    """Liczba boków płatka Kocha stopnia n (stopień 0 to trójkąt).

    Każdy bok zamienia się w 4 boki — napisz to rekurencyjnie.
    """
    return 'TODO'  # zamień na własny kod


def obwod_kocha(n, a):
    """Obwód płatka Kocha stopnia n, gdy bok trójkąta ma długość a.

    Każdy bok ma długość a / 3 ** n, a boków jest boki_kocha(n).
    """
    return 'TODO'  # zamień na własny kod


# ─────────────────────────────────────────────────────── ZADANIE 3
def drzewo(t, n, d):
    """Drzewo binarne stopnia n: pień długości d i dwie gałęzie.

    Stopień 0 to nic. Stopień n: pień długości d, potem w lewo o 30°
    drzewo stopnia n − 1 o pniu d / 2, w prawo o 30° (licząc od pnia)
    drugie takie drzewo i powrót na dół pnia. Żółw kończy tam, gdzie
    zaczął, i patrzy w tę samą stronę.
    """
    pass  # TODO


# ─────────────────────────────────────────────────────── ZADANIE 4
def koch(t, n, d):
    """Krzywa Kocha stopnia n o długości d (od początku do końca).

    Stopień 0 to odcinek d. Stopień n to cztery krzywe stopnia n − 1
    o długości d / 3 z obrotami: w lewo 60°, w prawo 120°, w lewo 60°.
    """
    pass  # TODO


def platek(t, n, d):
    """Płatek Kocha: trzy krzywe Kocha, po każdej obrót w prawo o 120°."""
    pass  # TODO


# ─────────────────────────────────────────────────────── ZADANIE 5
def dywan(n):
    """Dywan Sierpińskiego stopnia n jako lista napisów (3 ** n wierszy).

    Stopień 0 to ["#"]. Dywan stopnia n to 3 × 3 kopie dywanu stopnia
    n − 1, ale środkowa kopia jest pusta (same odstępy).
        dywan(1) → ["###", "# #", "###"]
    """
    return 'TODO'  # zamień na własny kod


# ─────────────────────────────────────────────────────── ZADANIE 6
def koch_kwadratowy(t, n, d):
    """Kwadratowa krzywa Kocha stopnia n o długości d — zmienione warunki.

    Stopień 0 to odcinek d. Stopień n to pięć krzywych stopnia n − 1
    o długości d / 3, a między nimi obroty: w lewo 90°, w prawo 90°,
    w prawo 90°, w lewo 90° (środkowa część to „wypustka” w kształcie
    kwadratu).
    """
    pass  # TODO


# ─────────────────────────────────────────────────────── ZADANIE 7
WIERZCHOLKI = [(0, 0), (1, 0), (0.5, 1)]


def ifs_krok(punkt, nr):
    """Jedno przekształcenie gry w chaos dla trójkąta Sierpińskiego.

    punkt to para (x, y), nr to 0, 1 albo 2 — numer wierzchołka
    z listy WIERZCHOLKI. Zwróć środek odcinka między punktem
    a tym wierzchołkiem, jako parę (x, y).
        ifs_krok((0, 0), 1) → (0.5, 0.0)
    """
    return 'TODO'  # zamień na własny kod


def gra_w_chaos(n, los):
    """Lista n punktów gry w chaos, zaczynając od punktu (0, 0).

    los to funkcja bez argumentów zwracająca 0, 1 albo 2 (w programie
    lambda: random.randint(0, 2), w testach — ustalony ciąg). Kolejny
    punkt to ifs_krok(poprzedni, los()). Punkt startowy nie należy do listy.
    """
    return 'TODO'  # zamień na własny kod


# ═══════════════════════════════════════════════════════ TESTY
import math


class _ZolwLiczacy:
    """Udaje żółwia: nic nie rysuje, liczy odcinki i pamięta pozycję."""

    def __init__(self):
        self.x, self.y, self.kat = 0.0, 0.0, 0.0
        self.odcinki = 0

    def forward(self, d):
        self.x += d * math.cos(math.radians(self.kat))
        self.y += d * math.sin(math.radians(self.kat))
        self.odcinki += 1

    def back(self, d):
        self.x -= d * math.cos(math.radians(self.kat))
        self.y -= d * math.sin(math.radians(self.kat))

    def left(self, kat):
        self.kat = (self.kat + kat) % 360

    def right(self, kat):
        self.kat = (self.kat - kat) % 360

    fd, bk, lt, rt = forward, back, left, right

    def stan(self):
        """(liczba odcinków, x, y, kierunek) — zaokrąglone."""
        return (self.odcinki, round(self.x, 6) + 0.0, round(self.y, 6) + 0.0,
                round(self.kat, 6) % 360)


def _rysuj(funkcja, *argumenty):
    t = _ZolwLiczacy()
    funkcja(t, *argumenty)
    return t.stan()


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

    print("Zadanie 1 — zbiór Cantora")
    licz(_test("cantor(0)", lambda: cantor(0), ["#"]))
    licz(_test("cantor(1)", lambda: cantor(1), ["###", "# #"]))
    licz(_test("cantor(2)", lambda: cantor(2), ["#########", "###   ###", "# #   # #"]))
    licz(_test("ostatni wiersz cantor(3): liczba '#'", lambda: cantor(3)[-1].count("#"), 8))

    print("\nZadanie 2 — płatek Kocha w liczbach")
    licz(_test("boki_kocha(0)", lambda: boki_kocha(0), 3))
    licz(_test("boki_kocha(3)", lambda: boki_kocha(3), 192))
    licz(_test("obwod_kocha(1, 3)", lambda: round(obwod_kocha(1, 3), 6), 12.0))
    licz(_test("obwod_kocha(2, 9)", lambda: round(obwod_kocha(2, 9), 6), 48.0))

    print("\nZadanie 3 — drzewo binarne (odcinki, x, y, kierunek)")
    licz(_test("drzewo(t, 1, 100)", lambda: _rysuj(drzewo, 1, 100), (1, 0.0, 0.0, 0.0)))
    licz(_test("drzewo(t, 4, 100)", lambda: _rysuj(drzewo, 4, 100), (15, 0.0, 0.0, 0.0)))
    licz(_test("drzewo(t, 8, 100)", lambda: _rysuj(drzewo, 8, 100), (255, 0.0, 0.0, 0.0)))

    print("\nZadanie 4 — krzywa i płatek Kocha (odcinki, x, y, kierunek)")
    licz(_test("koch(t, 0, 90)", lambda: _rysuj(koch, 0, 90), (1, 90.0, 0.0, 0.0)))
    licz(_test("koch(t, 1, 90)", lambda: _rysuj(koch, 1, 90), (4, 90.0, 0.0, 0.0)))
    licz(_test("koch(t, 3, 270)", lambda: _rysuj(koch, 3, 270), (64, 270.0, 0.0, 0.0)))
    licz(_test("platek(t, 2, 90)", lambda: _rysuj(platek, 2, 90), (48, 0.0, 0.0, 0.0)))

    print("\nZadanie 5 — dywan Sierpińskiego")
    licz(_test("dywan(0)", lambda: dywan(0), ["#"]))
    licz(_test("dywan(1)", lambda: dywan(1), ["###", "# #", "###"]))
    licz(_test("dywan(2): liczba '#'", lambda: "".join(dywan(2)).count("#"), 64))
    licz(_test("dywan(2)[4]", lambda: dywan(2)[4], "# #   # #"))
    licz(_test("dywan(3): wiersze i '#'",
               lambda: (len(dywan(3)), "".join(dywan(3)).count("#")), (27, 512)))

    print("\nZadanie 6 — kwadratowa krzywa Kocha (odcinki, x, y, kierunek)")
    licz(_test("koch_kwadratowy(t, 1, 90)", lambda: _rysuj(koch_kwadratowy, 1, 90), (5, 90.0, 0.0, 0.0)))
    licz(_test("koch_kwadratowy(t, 3, 270)", lambda: _rysuj(koch_kwadratowy, 3, 270), (125, 270.0, 0.0, 0.0)))

    print("\nZadanie 7 — gra w chaos (IFS)")
    licz(_test("ifs_krok((0, 0), 1)", lambda: ifs_krok((0, 0), 1), (0.5, 0.0)))
    licz(_test("ifs_krok((1, 1), 2)", lambda: ifs_krok((1, 1), 2), (0.75, 1.0)))
    licz(_test("ifs_krok((0.5, 0.5), 0)", lambda: ifs_krok((0.5, 0.5), 0), (0.25, 0.25)))
    ciag = iter([1, 2, 0])
    licz(_test("gra_w_chaos(3, ciąg 1, 2, 0)", lambda: gra_w_chaos(3, lambda: next(ciag)),
               [(0.5, 0.0), (0.5, 0.5), (0.25, 0.25)]))

    print(f"\nZaliczone: {z} z {w}")
    if z == w:
        print("Wszystko działa. Przepisz wyniki i odpowiedzi do karty pracy.")


RYSUJ = False   # zmień na True, żeby zobaczyć fraktale

if __name__ == "__main__":
    sprawdz()
    if RYSUJ:
        import turtle
        t = turtle.Turtle()
        t.speed(0)
        t.hideturtle()
        t.penup()
        t.goto(-200, 120)
        t.pendown()
        platek(t, 3, 150)
        t.penup()
        t.goto(120, -150)
        t.setheading(90)
        t.pendown()
        drzewo(t, 7, 120)
        turtle.done()
