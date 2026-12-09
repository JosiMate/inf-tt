# Algorytm Euklidesa i działania na ułamkach

!!! abstract "O tym temacie"

    **3 godziny lekcyjne** · Dział VI. Algorytmika i programowanie w języku
    Python · podstawa programowa **I.2a, I.3, II.1**

    Algorytm Euklidesa ma ponad 2300 lat i jest jednym z najstarszych
    algorytmów, jakie wciąż się stosuje — liczy **największy wspólny
    dzielnik** dwóch liczb. Bez niego nie skrócisz ułamka, nie dodasz
    dwóch ułamków o różnych mianownikach i nie wygenerujesz kluczy RSA.
    W tym temacie napiszesz dwie wersje algorytmu, policzysz, która jest
    szybsza, a potem zbudujesz z nich mały „kalkulator ułamków”, który —
    w odróżnieniu od arkusza — liczy **dokładnie**.

    ??? abstract "Plan trzech lekcji"

        | Lekcja | Sekcje | Ćwiczenia |
        | :---: | --- | --- |
        | 1 | 1–2: NWD, algorytm Euklidesa z odejmowaniem | 1–2 |
        | 2 | 3–4: wersja z resztą z dzielenia, liczba kroków, NWW | 3 |
        | 3 | 5–6: skracanie, dodawanie i mnożenie ułamków, ułamki egipskie | 4–5 |

??? rozgrzewka "Na rozgrzewkę — 3 minuty, bez zaglądania"

    Odpowiedz w zeszycie, zanim zaczniesz nowy temat. Odpowiedzi rozwiń
    dopiero wtedy, gdy wszyscy skończą — nie liczą się do oceny.

    1. **Z poprzedniej lekcji.** Zapisz `−1` w kodzie U2 na ośmiu bitach.
    2. **Sprzed kilku tygodni.** Rozłóż na czynniki pierwsze 84 i 90.
    3. **Z dawniejszych tematów.** W arkuszu wpisano w komórce `0,33` zamiast `1/3` i pomnożono przez 3. Co wyszło i dlaczego to problem?

    ??? success "Odpowiedzi"

        1. `11111111`.
        2. `84 = 2 · 2 · 3 · 7`, `90 = 2 · 3 · 3 · 5`. Wspólne czynniki to 2 i 3 — ich iloczyn, 6, to największy wspólny dzielnik. Dziś policzysz go bez rozkładu.
        3. `0,99` zamiast 1 — ułamek zapisany w przybliżeniu daje błąd zaokrąglenia. Dziś będziesz liczyć na ułamkach zwykłych, dokładnie.

!!! success "Kryteria sukcesu — sprawdź się na koniec tematu"

    Po tym temacie:

    1. Policzę NWD dwóch liczb algorytmem Euklidesa w wersji z odejmowaniem i z resztą z dzielenia — na kartce, w tabeli.
    2. Napiszę obie wersje w Pythonie i porównam liczbę kroków.
    3. Policzę NWW ze wzoru `NWD · NWW = a · b`.
    4. Skrócę ułamek i sprowadzę dwa ułamki do wspólnego mianownika za pomocą NWD i NWW.
    5. Napiszę funkcje dodające i mnożące ułamki zapisane jako para (licznik, mianownik).

!!! tip "Przykłady uruchomisz na tej stronie"

    Pod przykładami są okienka z Pythonem: zmień kod i kliknij **▶ Uruchom**
    (albo ++ctrl+enter++). **Zanim klikniesz, przewiduj** wynik — sprawdzisz
    go w ramce „Przewiduj, potem sprawdź wynik”. Pod ćwiczeniami są
    podpowiedzi; odsłaniaj je po kolei, dopiero gdy utkniesz.

---

## 1. Największy wspólny dzielnik

**NWD(a, b)** to największa liczba, która dzieli bez reszty i `a`, i `b`.
Przykład z życia: masz 84 jabłka i 90 gruszek i chcesz zrobić jak
najwięcej **jednakowych** paczek, nie zostawiając niczego. Paczek będzie
NWD(84, 90) = 6, w każdej 14 jabłek i 15 gruszek.

Z rozgrzewki znasz jeden sposób: rozłożyć obie liczby na czynniki
pierwsze i pomnożyć wspólne. Działa, ale rozkład dużych liczb jest bardzo
wolny — w poprzednim temacie widziałeś, że na tym opiera się RSA.
Euklides wymyślił sposób, który rozkładu w ogóle nie potrzebuje.

Liczby, których NWD wynosi 1, nazywamy **względnie pierwszymi** — na
przykład 8 i 15, choć żadna z nich nie jest pierwsza.

---

## 2. Algorytm Euklidesa z odejmowaniem

Obserwacja: jeśli `d` dzieli `a` i `b`, to dzieli też ich różnicę `a − b`.
Dlatego **NWD(a, b) = NWD(a − b, b)** dla `a > b`. Odejmujemy mniejszą
liczbę od większej, aż obie będą równe — ta liczba to NWD.

| krok | a | b | działanie |
| :---: | :---: | :---: | --- |
| 0 | 84 | 90 | `b > a`: b = 90 − 84 |
| 1 | 84 | 6 | `a > b`: a = 84 − 6 |
| 2 | 78 | 6 | a = 78 − 6 |
| … | … | 6 | … odejmujemy szóstkę jeszcze 11 razy |
| 14 | 6 | 6 | równe — **NWD = 6** |

```python
def nwd_odejmowanie(a, b):
    while a != b:
        if a > b:
            a = a - b
        else:
            b = b - a
    return a

print(nwd_odejmowanie(84, 90), nwd_odejmowanie(1071, 462), nwd_odejmowanie(8, 15))
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    6 21 1
    ```

!!! example "Przewiduj"

    Ile odejmowań wykona ta funkcja dla `a = 1000`, `b = 1`? Co się stanie
    dla `a = 0`, `b = 5`?

    ??? success "Przewiduj, potem sprawdź wynik"

        Dla `(1000, 1)` — **999** odejmowań, za każdym razem tylko o 1.
        Dla `(0, 5)` program się **zapętli**: `5 − 0 = 5` w nieskończoność.
        Wersja z odejmowaniem wymaga `a, b ≥ 1`.

---

## 3. Wersja z resztą z dzielenia

Długie serie odejmowania tej samej liczby to po prostu dzielenie z resztą:
odjęcie 6 od 84 tyle razy, ile się da, zostawia `84 % 6`. Stąd szybsza
wersja: **NWD(a, b) = NWD(b, a % b)**, aż druga liczba będzie zerem.

| a | b | a % b |
| :---: | :---: | :---: |
| 1071 | 462 | 147 |
| 462 | 147 | 21 |
| 147 | 21 | 0 |
| 21 | 0 | — **NWD = 21** |

```python
def nwd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

print(nwd(1071, 462), nwd(84, 90), nwd(12, 0))
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    21 6 12
    ```

    Zapis `a, b = b, a % b` przypisuje obie wartości **naraz** — prawa
    strona jest liczona, zanim zmieni się `a`. Dla `(84, 90)` pierwszy krok
    zamienia liczby miejscami: `84 % 90 = 84`.

---

## 4. Ile kroków i NWW

| para | z odejmowaniem | z resztą |
| --- | ---: | ---: |
| 84, 90 | 14 | 3 |
| 1071, 462 | 11 | 3 |
| 1000, 1 | 999 | 1 |
| 832 040, 514 229 | 28 | 28 |

Ostatni wiersz to dwie kolejne **liczby Fibonacciego** — najgorszy przypadek
dla wersji z resztą: każda reszta jest tylko trochę mniejsza od dzielnika,
więc w każdym kroku iloraz wynosi 1 i obie wersje wykonują te same kroki.
Nawet wtedy liczba kroków rośnie jak **liczba cyfr**, a nie jak sama liczba
— dlatego algorytm Euklidesa radzi sobie z liczbami o setkach cyfr.

**Najmniejsza wspólna wielokrotność** NWW(a, b) to najmniejsza liczba
podzielna przez `a` i przez `b`. Liczy się ją przez NWD:

```text
NWD(a, b) · NWW(a, b) = a · b      →      NWW(a, b) = a · b // NWD(a, b)
```

NWW(84, 90) = 84 · 90 // 6 = 1260.

!!! example "Przewiduj"

    Autobus linii A odjeżdża co 12 minut, linii B co 18 minut. O 7:00
    odjechały razem. Kiedy znów odjadą jednocześnie?

    ??? success "Przewiduj, potem sprawdź wynik"

        Po NWW(12, 18) = 12 · 18 / 6 = **36** minutach, o 7:36.

---

## 5. Ułamki

Ułamek w programie to para liczb całkowitych: licznik i mianownik.
Wszystkie działania sprowadzają się do NWD i NWW:

| działanie | jak | przykład |
| --- | --- | --- |
| skracanie | podziel licznik i mianownik przez ich NWD | `252/198`: NWD = 18 → `14/11` |
| dodawanie | wspólny mianownik `m = NWW(m₁, m₂)`, liczniki rozszerz, dodaj, skróć | `5/12 + 7/18 = 15/36 + 14/36 = 29/36` |
| mnożenie | licznik · licznik, mianownik · mianownik, skróć | `9/14 · 7/12 = 63/168 = 3/8` |

Umowa o znaku: mianownik zawsze dodatni, minus trzymamy w liczniku —
`6/−8` zapisujemy jako `−3/4`. Dzięki temu każdy ułamek ma **jeden**
zapis i łatwo je porównywać.

Python ma ułamki wbudowane w module `fractions` — przydaje się do
sprawdzenia twoich funkcji:

```python
from fractions import Fraction
print(Fraction(5, 12) + Fraction(7, 18))
print(0.1 + 0.2, Fraction(1, 10) + Fraction(2, 10))
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    29/36
    0.30000000000000004 3/10
    ```

    Na ułamkach zwykłych `1/10 + 2/10` daje dokładnie `3/10` — bez błędu
    zaokrąglenia, który znasz z liczb zmiennoprzecinkowych.

---

## 6. Ułamki egipskie

Starożytni Egipcjanie zapisywali ułamki jako sumy **różnych** ułamków
z licznikiem 1: `3/4 = 1/2 + 1/4`. Fibonacci w 1202 r. opisał metodę,
która zawsze działa: **weź największy ułamek `1/k`, który się mieści,
odejmij go i powtarzaj**.

`4/13`: największe `1/k ≤ 4/13` to `1/4` (bo `13/4 = 3,25`, w górę 4).
Zostaje `4/13 − 1/4 = 3/52`. Dalej `1/18`, zostaje `1/468`. Wynik:
`4/13 = 1/4 + 1/18 + 1/468`.

Zaokrąglenie dzielenia w górę bez ułamków znasz z tematu „Od problemu do
programu”: `(m + l − 1) // l`.

!!! warning "Najczęstsze błędy"

    | Objaw | Przyczyna | Co zrobić |
    | --- | --- | --- |
    | program się zapętla | wersja z odejmowaniem dla zera | wersja z odejmowaniem tylko dla `a, b ≥ 1`; dla zera — wersja z resztą |
    | NWD zawsze równe pierwszej liczbie | `a = b` i `b = a % b` w osobnych wierszach — `a` już zmienione | `a, b = b, a % b` w jednym wierszu |
    | `TypeError: unsupported operand … tuple` | funkcja `nwd` zwraca parę, a liczysz na niej jak na liczbie | weź pierwszy element: `nwd(a, b)[0]` |
    | wynik `5.0/6.0` | dzielenie `/` daje liczbę rzeczywistą | `//` — dzielenie całkowite |
    | `skroc(6, -8)` daje `(3, -4)` | minus w mianowniku | gdy mianownik ujemny, zmień znak obu liczb |
    | NWD ujemne | `a % b` dla liczb ujemnych | licz NWD z `abs(licznik)` |

---

## Ćwiczenia

Pobierz szkielet z gotowymi testami. Uzupełniasz siedem funkcji — ostatnią
na ocenę wyższą. Minimum dla wszystkich: ćwiczenia 1–3.

[:material-language-python: Szkielet z testami (.py)](../pliki/euklides-szkielet.py){ .md-button .md-button--primary download="euklides-szkielet.py" }

W okienku niżej ten sam szkielet jest już wczytany: uzupełniasz funkcje,
a **▶ Uruchom** wykonuje cały plik razem z testami. Okienko pamięta twój kod
tylko w tej przeglądarce — na koniec lekcji zapisz go przyciskiem
**⤓ Zapisz .py**.

<div class="py-konsola" data-plik="../../pliki/euklides-szkielet.py" data-nazwa="euklides.py"></div>

!!! note "Ćwiczenie 1. Na kartce"

    1. Policz NWD(252, 198) obiema wersjami, w tabelach jak w sekcjach 2 i 3. Ile kroków ma każda?
    2. Policz NWW(252, 198).
    3. Skróć `252/198`, oblicz `1/6 + 3/10` i `9/14 · 7/12`.
    4. Rozłóż na ułamki egipskie `5/6` i `3/7`.

!!! note "Ćwiczenie 2. Dwie wersje NWD"

    Uzupełnij `nwd_odejmowanie` i `nwd` (zadania 1 i 2). Obie zwracają
    **parę**: NWD i liczbę kroków (odejmowań albo obliczeń reszty).

    ??? tip "Podpowiedź 1"

        Przepisz funkcje z sekcji 2 i 3 i dodaj licznik `kroki`.

    ??? tip "Podpowiedź 2"

        Licznik zwiększasz raz w każdym obrocie pętli `while`. Na końcu `return a, kroki`.

    ??? tip "Podpowiedź 3"

        `while b != 0:` → `a, b = b, a % b` → `kroki += 1`; po pętli `return a, kroki`.

!!! note "Ćwiczenie 3. NWW"

    Uzupełnij `nww` (zadanie 2) jednym wierszem. W karcie pracy rozwiąż
    zadanie z autobusami dla linii odjeżdżających co 14 i co 21 minut.

    ??? tip "Podpowiedź 1"

        Wzór jest w sekcji 4.

    ??? tip "Podpowiedź 2"

        `nwd(a, b)` zwraca parę — sam NWD to `nwd(a, b)[0]`.

    ??? tip "Podpowiedź 3"

        `return a * b // nwd(a, b)[0]`

!!! note "Ćwiczenie 4. Kalkulator ułamków (na ocenę dobrą)"

    Uzupełnij `skroc`, `dodaj_ulamki` i `pomnoz_ulamki` (zadania 3 i 4).
    Dodawanie i mnożenie mają korzystać z `skroc`.

    ??? tip "Podpowiedź 1"

        `skroc`: najpierw zajmij się znakiem mianownika, potem podziel obie liczby przez NWD.

    ??? tip "Podpowiedź 2"

        `if mianownik < 0: licznik, mianownik = -licznik, -mianownik`, potem `d = nwd(abs(licznik), mianownik)[0]`. Dla licznika 0 wyjdzie `d = mianownik` — i dobrze.

    ??? tip "Podpowiedź 3"

        `dodaj_ulamki`: `m = nww(m1, m2)`, `return skroc(l1 * (m // m1) + l2 * (m // m2), m)`. Mnożenie: `return skroc(l1 * l2, m1 * m2)`.

!!! note "Ćwiczenie 5. Ułamki egipskie (na ocenę bardzo dobrą)"

    Uzupełnij `egipski` (zadanie 5). Potem uruchom `print(egipski(5, 121))`
    i zapisz w karcie pracy, ile cyfr ma ostatni mianownik. Co z tego
    wynika o metodzie zachłannej?

    ??? tip "Podpowiedź 1"

        Pętla trwa, dopóki licznik nie jest zerem. W każdym obrocie: znajdź `k`, dopisz je, odejmij `1/k`.

    ??? tip "Podpowiedź 2"

        `k = (mianownik + licznik - 1) // licznik`. Odjęcie `1/k` od `l/m` to `(l·k − m) / (m·k)` — od razu skróć.

    ??? tip "Podpowiedź 3"

        `licznik, mianownik = skroc(licznik * k - mianownik, mianownik * k)`.

## Sprawdź się

<div class="quiz" markdown="0">
<script type="application/json">
[
 {
  "pytanie": "Ile wynosi NWD(48, 36)?",
  "odpowiedz": ["12"],
  "wyjasnienie": "48 % 36 = 12, 36 % 12 = 0, więc NWD = 12."
 },
 {
  "pytanie": "Na jakiej obserwacji opiera się algorytm Euklidesa z odejmowaniem?",
  "opcje": [
   "Każdy wspólny dzielnik a i b dzieli też a − b",
   "NWD jest zawsze liczbą pierwszą",
   "NWD(a, b) = a · b",
   "Większa liczba zawsze dzieli się przez mniejszą"
  ],
  "poprawna": 0,
  "wyjasnienie": "Skoro d dzieli a i b, dzieli też ich różnicę — więc para (a − b, b) ma te same wspólne dzielniki co (a, b). NWD nie musi być liczbą pierwszą: NWD(84, 90) = 6."
 },
 {
  "pytanie": "Jakie wartości przyjmuje para (a, b) w algorytmie z resztą dla NWD(30, 12)?",
  "opcje": [
   "(30, 12) → (12, 6) → (6, 0)",
   "(30, 12) → (18, 12) → (6, 12) → (6, 6)",
   "(30, 12) → (12, 2) → (2, 0)",
   "(30, 12) → (2, 6) → (6, 0)"
  ],
  "poprawna": 0,
  "wyjasnienie": "30 % 12 = 6, 12 % 6 = 0 — NWD = 6. Druga odpowiedź to kroki wersji z odejmowaniem."
 },
 {
  "pytanie": "Co się stanie w wersji z odejmowaniem dla a = 0, b = 7?",
  "opcje": ["Zwróci 7", "Zwróci 0", "Pętla nigdy się nie skończy", "Błąd dzielenia przez zero"],
  "poprawna": 2,
  "wyjasnienie": "a ≠ b, więc b = 7 − 0 = 7 w kółko. Wersja z resztą dla (0, 7) zwraca poprawnie 7, bo 0 % 7 = 0."
 },
 {
  "pytanie": "Ile wynosi NWW(6, 10)?",
  "opcje": ["60", "30", "2", "16"],
  "poprawna": 1,
  "wyjasnienie": "NWW = 6 · 10 / NWD(6, 10) = 60 / 2 = 30. 60 to wspólna wielokrotność, ale nie najmniejsza."
 },
 {
  "pytanie": "Ile to jest 1/4 + 1/6? Podaj w postaci l/m.",
  "odpowiedz": ["5/12"],
  "wyjasnienie": "NWW(4, 6) = 12: 1/4 = 3/12, 1/6 = 2/12, razem 5/12 — ułamek nieskracalny."
 },
 {
  "pytanie": "Jak zapisać w postaci nieskracalnej ułamek 10/−4 zgodnie z umową o znaku?",
  "opcje": ["5/−2", "−5/2", "−10/4", "5/2"],
  "poprawna": 1,
  "wyjasnienie": "Skracamy przez NWD = 2 i przenosimy minus do licznika, żeby mianownik był dodatni."
 },
 {
  "pytanie": "Dlaczego algorytm Euklidesa z resztą jest szybki nawet dla liczb o setkach cyfr?",
  "opcje": [
   "Bo liczba kroków rośnie mniej więcej jak liczba cyfr, a nie jak wartość liczby",
   "Bo zawsze wykonuje najwyżej 3 kroki",
   "Bo rozkłada liczby na czynniki pierwsze",
   "Bo nie jest szybki — dla dużych liczb trwa latami"
  ],
  "poprawna": 0,
  "wyjasnienie": "Reszty maleją bardzo szybko — co dwa kroki co najmniej o połowę. Nawet w najgorszym przypadku (kolejne liczby Fibonacciego) kroków jest kilka razy więcej niż cyfr."
 }
]
</script>
</div>

## Karta pracy

Wypełnij kartę na tej stronie, a potem pobierz gotowy dokument Worda i oddaj
go przez **Zadania domowe w dzienniku VULCAN** — termin: najbliższa lekcja.
Do zrzutów ekranu wystarczy klawisz ++print-screen++ albo ++win+shift+s++.

<div class="kp-podsumowanie" data-karta="algorytm-euklidesa"></div>

<span id="karta" class="kp-kotwica"></span>

???+ karta "Rozwiń kartę pracy"

    <div class="karta-pracy" data-karta="algorytm-euklidesa"></div>

---

*Algorytm opisał Euklides w „Elementach” (ok. 300 r. p.n.e.), metodę
rozkładu na ułamki egipskie — Fibonacci w „Liber Abaci” (1202). Liczby
kroków w sekcji 4 policzono funkcjami ze szkieletu w grudniu 2026 r.*

Poprzedni temat: [Działania na liczbach w systemach innych niż dziesiętny](dzialania-w-systemach-liczbowych.md) ·
następny: [Szyfr Cezara i inne szyfry podstawieniowe](szyfr-cezara.md).
