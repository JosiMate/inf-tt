# Od problemu do programu

!!! abstract "O tym temacie"

    **3 godziny lekcyjne** · Dział VI. Algorytmika i programowanie w języku
    Python · podstawa programowa **I.1, I.2, I.3, II.1**

    Program nie zaczyna się od pisania kodu, tylko od pytania: **co dokładnie
    ma powstać z jakich danych?** W tym temacie przejdziesz całą drogę — od
    opisu problemu, przez specyfikację i algorytm, do działającego programu
    w Pythonie, który sam sprawdzisz testami. Python jest dla ciebie nowym
    językiem, ale zmienne, typy i instrukcje znasz już z JavaScriptu — tu
    zobaczysz, że wyglądają podobnie, tylko z mniejszą liczbą nawiasów.

    ??? abstract "Plan trzech lekcji"

        | Lekcja | Sekcje | Ćwiczenia |
        | :---: | --- | --- |
        | 1 | 1–2: problem, specyfikacja, algorytm i sposoby jego zapisu | 1 |
        | 2 | 3–4: pierwszy program, dane wejściowe, instrukcja warunkowa | 2–3 |
        | 3 | 5–6: pętle, testowanie, tabela śledzenia | 4–5 |

??? rozgrzewka "Na rozgrzewkę — 3 minuty, bez zaglądania"

    Odpowiedz w zeszycie, zanim zaczniesz nowy temat. Odpowiedzi rozwiń
    dopiero wtedy, gdy wszyscy skończą — nie liczą się do oceny.

    1. **Z poprzedniej lekcji.** Jak wkleić wykres z arkusza do dokumentu, żeby zmienił się sam po zmianie danych w arkuszu?
    2. **Sprzed kilku tygodni.** Co zwróci formuła `=JEŻELI(A1>=50;"zaliczone";"poprawa")`, gdy w `A1` jest liczba 50?
    3. **Z dawniejszych tematów.** Czym w JavaScripcie różni się zmienna zadeklarowana przez `let` od stałej `const`?

    ??? success "Odpowiedzi"

        1. Wkleić go **z łączem** (wklejanie specjalne → połącz) — dokument pamięta, skąd pochodzą dane.
        2. `zaliczone` — warunek `50 >= 50` jest prawdziwy. Dziś zapiszesz to samo w Pythonie instrukcją `if`.
        3. Wartość zmiennej `let` można zmieniać, stałej `const` — nie. W Pythonie nie ma słowa do deklarowania: zmienna powstaje przy pierwszym przypisaniu.

!!! success "Kryteria sukcesu — sprawdź się na koniec tematu"

    Po tym temacie:

    1. Zapiszę specyfikację problemu: dane, ich ograniczenia i oczekiwany wynik.
    2. Zapiszę algorytm listą kroków i schematem blokowym, a potem przełożę go na Pythona.
    3. Napiszę program, który wczytuje liczby przez `input()`, liczy i wypisuje wynik przez `print()`.
    4. Użyję instrukcji `if`/`elif`/`else` i pętli `for` oraz `while` tam, gdzie wymaga tego algorytm.
    5. Dobiorę dane testowe, także przypadki brzegowe, i prześledzę działanie programu w tabeli.

!!! tip "Przykłady uruchomisz na tej stronie"

    Pod przykładami są okienka z Pythonem: zmień kod i kliknij **▶ Uruchom**
    (albo ++ctrl+enter++). **Zanim klikniesz, przewiduj** wynik — sprawdzisz
    go w ramce „Przewiduj, potem sprawdź wynik”. W ćwiczeniach przycisk
    **✓ Sprawdź** uruchamia twój program na kilku zestawach danych. Pod
    trudniejszymi ćwiczeniami są podpowiedzi; odsłaniaj je po kolei, dopiero
    gdy utkniesz.

---

## 1. Problem i specyfikacja

Kierownik parkingu mówi: „Chcę, żeby automat sam liczył opłatę”. To jest
**problem**, ale jeszcze nie zadanie dla programisty — brakuje odpowiedzi na
kilka pytań. Ile kosztuje godzina? Czy zaczęta godzina liczy się jako pełna?
Czy jest okres bezpłatny? Dopiero gdy je zadasz, możesz napisać
**specyfikację**:

| Część specyfikacji | Dla parkingu |
| --- | --- |
| **Dane** | `t` — czas postoju w minutach, liczba całkowita, `0 ≤ t ≤ 1440` |
| **Wynik** | opłata w złotych, liczba całkowita |
| **Związek danych z wynikiem** | pierwsze 15 minut bezpłatnie; potem 4 zł za każdą **zaczętą** godzinę liczoną od początku postoju |

Specyfikacja to umowa: każdy, kto ją przeczyta, policzy ten sam wynik.
Sprawdź to na przykładach, zanim cokolwiek zaprogramujesz.

!!! example "Przewiduj"

    Ile zapłaci kierowca, który stał 15 minut? A ile ten, który stał 61 minut?

    ??? success "Przewiduj, potem sprawdź wynik"

        15 minut — **0 zł** (mieści się w okresie bezpłatnym). 61 minut —
        **8 zł**: zaczęły się dwie godziny, bo 61 minut to godzina i jeszcze
        jedna minuta.

Te dwa przykłady to już **dane testowe** — gotowy program musi dać te same
wyniki. Zapamiętaj zasadę: **przykłady z wynikami piszesz przed programem**,
a nie po nim.

---

## 2. Algorytm i sposoby jego zapisu

**Algorytm** to skończony ciąg jednoznacznych kroków, który z danych
spełniających specyfikację prowadzi do poprawnego wyniku. Ważne są trzy
słowa:

- **skończony** — algorytm kiedyś się zatrzymuje;
- **jednoznaczny** — każdy wykonawca w każdym kroku wie, co zrobić;
- **poprawny** — dla każdych dopuszczalnych danych daje wynik zgodny ze specyfikacją.

Ten sam algorytm można zapisać na kilka sposobów.

**Lista kroków** — dla opłaty za parking:

1. Wczytaj `t`.
2. Jeżeli `t ≤ 15`, opłata wynosi 0 — przejdź do kroku 4.
3. Policz liczbę zaczętych godzin `g = (t + 59) // 60`; opłata wynosi `4 · g`.
4. Wypisz opłatę. Zakończ.

**Schemat blokowy** pokazuje to samo rysunkiem. Używa kilku umownych figur:

| Figura | Znaczenie |
| --- | --- |
| owal | start i stop |
| równoległobok | wczytanie danych albo wypisanie wyniku |
| prostokąt | obliczenie, przypisanie |
| romb | warunek — wychodzą z niego dwie strzałki: TAK i NIE |

```text
        ( START )
            |
      / wczytaj t /
            |
        < t <= 15 ? > --TAK--> [ opłata = 0 ] -----------+
            | NIE                                        |
  [ g = (t + 59) // 60 ]                                 |
            |                                            |
  [ opłata = 4 * g ]                                     |
            |                                            |
            +<-------------------------------------------+
            |
    / wypisz opłata /
            |
         ( STOP )
```

**Pseudokod** to zapis podobny do programu, ale bez pilnowania składni
konkretnego języka. **Program** w Pythonie jest już zapisem, który wykona
komputer:

```python
t = int(input())
if t <= 15:
    oplata = 0
else:
    g = (t + 59) // 60
    oplata = 4 * g
print(oplata)
```

<div class="py-konsola" data-wejscie="61"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    61
    8
    ```

    Pierwszy wiersz to dane, które okienko wpisało za ciebie do `input()`.
    Zmień dane wejściowe na `15`, `16`, `60` i `1440`. Wynik dla `16` to 4 zł — czy zgadza się ze specyfikacją?

!!! question "Skąd `(t + 59) // 60`?"

    `//` to **dzielenie całkowite** — reszta jest odrzucana. `61 // 60` daje
    1, a nam potrzeba liczby **zaczętych** godzin, czyli 2. Dodanie 59
    przed dzieleniem „podbija” każdą niepełną godzinę do pełnej:
    `(61 + 59) // 60 = 2`, ale `(60 + 59) // 60 = 1`. To częsta sztuczka —
    zaokrąglenie w górę bez ułamków.

---

## 3. Pierwszy program: wejście, obliczenie, wyjście

Prawie każdy prosty program ma trzy części: **wczytaj — policz — wypisz**.

```python
imie = input("Jak masz na imię? ")
rok = int(input("W którym roku się urodziłeś? "))
wiek = 2027 - rok
print("Cześć,", imie)
print("W 2027 roku skończysz", wiek, "lat.")
```

<div class="py-konsola" data-wejscie="Ola&#10;2011"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    Jak masz na imię? Ola
    W którym roku się urodziłeś? 2011
    Cześć, Ola
    W 2027 roku skończysz 16 lat.
    ```

Co tu jest nowego w porównaniu z JavaScriptem:

| JavaScript | Python | Uwagi |
| --- | --- | --- |
| `let wiek = 16;` | `wiek = 16` | bez słowa kluczowego i bez średnika |
| `console.log("Wiek:", wiek);` | `print("Wiek:", wiek)` | `print` rozdziela argumenty spacją |
| `prompt("Imię?")` | `input("Imię? ")` | zawsze zwraca **napis** |
| `{ … }` wokół bloku | **wcięcie** 4 spacje | wcięcie jest częścią składni |
| `Math.floor(a / b)` | `a // b` | dzielenie całkowite |
| `a % b` | `a % b` | reszta z dzielenia — tak samo |

!!! example "Przewiduj"

    Co wypisze `print(input() + input())`, gdy wpiszesz `2` i `3`?

    ??? success "Przewiduj, potem sprawdź wynik"

        `23`. `input()` zwraca napisy, a `+` na napisach je skleja. Żeby
        dodać liczby, zamień napisy na liczby: `int(input()) + int(input())`.

---

## 4. Instrukcja warunkowa

Algorytm często musi wybrać jedną z kilku dróg. W Pythonie robi to `if`,
`elif` (skrót od *else if*) i `else`. Warunki sprawdzane są **po kolei** —
wykona się blok pierwszego prawdziwego.

```python
punkty = int(input())
if punkty >= 90:
    ocena = 5
elif punkty >= 75:
    ocena = 4
elif punkty >= 50:
    ocena = 3
elif punkty >= 30:
    ocena = 2
else:
    ocena = 1
print(ocena)
```

<div class="py-konsola" data-wejscie="75"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    75
    4
    ```

    Przy 75 punktach pierwszy warunek jest fałszywy, drugi prawdziwy —
    kolejnych Python już nie sprawdza.

Operatory porównania: `==` (równe), `!=` (różne), `<`, `<=`, `>`, `>=`.
Warunki łączysz słowami `and`, `or`, `not` — w JavaScripcie były to `&&`,
`||`, `!`.

---

## 5. Pętle

Gdy krok trzeba powtórzyć, używasz pętli.

**`for`** — gdy wiesz, ile razy. `range(1, n + 1)` daje liczby od 1 do `n`
(górna granica nie jest wliczana).

```python
n = 5
suma = 0
for i in range(1, n + 1):
    suma = suma + i
print(suma)
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    15
    ```

**`while`** — gdy powtarzasz, **dopóki** warunek jest prawdziwy, i nie wiesz
z góry, ile będzie obrotów. Ten program liczy cyfry liczby, odcinając je od
końca:

```python
n = 2027
cyfry = 0
while n > 0:
    n = n // 10
    cyfry = cyfry + 1
print(cyfry)
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    4
    ```

Ta para operacji — `n % 10` (ostatnia cyfra) i `n // 10` (liczba bez
ostatniej cyfry) — wróci w prawie każdym temacie tego działu.

---

## 6. Testowanie i tabela śledzenia

Program, który działa dla jednego przykładu, nie musi działać dla
wszystkich. Dane testowe dobieraj tak, żeby sprawdziły każdą drogę
algorytmu:

| Rodzaj testu | Dla parkingu | Po co |
| --- | --- | --- |
| typowy | `t = 100` → 8 | czy w ogóle liczy |
| **brzegowy** | `t = 15` → 0, `t = 16` → 4, `t = 60` → 4, `t = 61` → 8 | czy granice warunków są po właściwej stronie |
| skrajny | `t = 0` → 0, `t = 1440` → 96 | najmniejsze i największe dane ze specyfikacji |

Najwięcej błędów siedzi na granicach: `<` zamiast `<=`, `range(1, n)`
zamiast `range(1, n + 1)`.

Gdy program daje zły wynik, **prześledź go w tabeli**: jeden wiersz to
jeden obrót pętli, kolumny to zmienne. Dla programu liczącego cyfry, `n = 2027`:

| obrót | `n` przed | `n // 10` | `cyfry` po |
| :---: | :---: | :---: | :---: |
| 1 | 2027 | 202 | 1 |
| 2 | 202 | 20 | 2 |
| 3 | 20 | 2 | 3 |
| 4 | 2 | 0 | 4 |

Po czwartym obrocie `n = 0`, warunek `n > 0` jest fałszywy — pętla się
kończy.

!!! example "Przewiduj"

    Co wypisze program liczący cyfry dla `n = 0`? Czy to zgodne z prawdą?

    ??? success "Przewiduj, potem sprawdź wynik"

        Wypisze `0`, bo warunek `0 > 0` jest fałszywy od razu. A liczba 0 ma
        jedną cyfrę — to **przypadek brzegowy**, którego algorytm nie
        obsługuje. Poprawka: przed pętlą `if n == 0: cyfry = 1`.

!!! warning "Najczęstsze błędy"

    | Objaw | Przyczyna | Co zrobić |
    | --- | --- | --- |
    | `TypeError: can only concatenate str` | dodajesz napis z `input()` do liczby | zamień: `int(input())` |
    | `IndentationError` | wcięcia niejednakowe albo brak wcięcia po `:` | 4 spacje w każdym bloku |
    | wynik `23` zamiast `5` | sklejone napisy | `int()` przy wczytywaniu |
    | suma o jeden wyraz za mała | `range(1, n)` nie obejmuje `n` | `range(1, n + 1)` |
    | program „wisi” | warunek `while` nigdy nie staje się fałszywy | sprawdź, czy zmienna w warunku zmienia się w pętli |
    | zły wynik na granicy | `<` zamiast `<=` | test brzegowy dla każdej granicy |

---

## Ćwiczenia

Minimum dla wszystkich: ćwiczenia 1–3. Ćwiczenie 4 — na ocenę dobrą,
ćwiczenie 5 — na bardzo dobrą. W ćwiczeniach 2–5 kliknij **✓ Sprawdź** —
testy uruchomią twój program na kilku zestawach danych. Nie wypisuj nic
poza wynikiem: testy porównują dokładnie to, co pokazuje `print()`.

!!! note "Ćwiczenie 1. Specyfikacja i algorytm na kartce"

    Kino sprzedaje bilety: dzieci do 3 lat wchodzą **bezpłatnie**, osoby
    w wieku 4–17 lat i od 65 lat płacą **ulgowy** (18 zł), pozostałe —
    **normalny** (28 zł).

    1. Zapisz specyfikację: dane (z zakresem), wynik.
    2. Zapisz algorytm listą kroków i narysuj schemat blokowy.
    3. Wypisz co najmniej sześć danych testowych z wynikami, w tym wszystkie granice.

!!! note "Ćwiczenie 2. Ile to godzin?"

    Program wczytuje liczbę sekund `s` (`0 ≤ s < 86400`) i wypisuje ją jako
    godziny, minuty i sekundy, dokładnie w postaci `1 godz. 2 min 5 s`
    (dla `s = 3725`).

    ```python
    s = int(input())
    # TODO: policz godziny, minuty i sekundy
    print(s)
    ```

    <div class="py-konsola" data-nazwa="opp-cw2.py" data-wejscie="3725"><script type="application/json" class="py-testy">[
     {"wejscie": "3725", "wynik": "1 godz. 2 min 5 s"},
     {"wejscie": "59", "wynik": "0 godz. 0 min 59 s"},
     {"wejscie": "3600", "wynik": "1 godz. 0 min 0 s"},
     {"wejscie": "86399", "wynik": "23 godz. 59 min 59 s"}
    ]</script></div>

    ??? tip "Podpowiedź 1"

        Ile sekund ma godzina? Ile pełnych godzin mieści się w `s`?

    ??? tip "Podpowiedź 2"

        Pełne godziny: `s // 3600`. Co zostaje: `s % 3600` — z tej reszty tak samo policz minuty.

    ??? tip "Podpowiedź 3"

        `g = s // 3600`, `m = s % 3600 // 60`, `sek = s % 60`, a na koniec
        `print(g, "godz.", m, "min", sek, "s")` — `print` sam wstawi spacje.

!!! note "Ćwiczenie 3. Bilet do kina"

    Zaprogramuj algorytm z ćwiczenia 1. Program wczytuje wiek i wypisuje cenę
    biletu w złotych: `0`, `18` albo `28`.

    ```python
    wiek = int(input())
    # TODO
    ```

    <div class="py-konsola" data-nazwa="opp-cw3.py" data-wejscie="17"><script type="application/json" class="py-testy">[
     {"wejscie": "2", "wynik": "0"},
     {"wejscie": "3", "wynik": "0"},
     {"wejscie": "4", "wynik": "18"},
     {"wejscie": "17", "wynik": "18"},
     {"wejscie": "18", "wynik": "28"},
     {"wejscie": "64", "wynik": "28"},
     {"wejscie": "65", "wynik": "18"}
    ]</script></div>

    ??? tip "Podpowiedź 1"

        Trzy różne wyniki — więc `if`, `elif`, `else`. Który warunek sprawdzić najpierw?

    ??? tip "Podpowiedź 2"

        Ulgowy przysługuje w dwóch przedziałach — połącz je słowem `or`.

    ??? tip "Podpowiedź 3"

        `if wiek <= 3:` → 0; `elif wiek <= 17 or wiek >= 65:` → 18; `else:` → 28.
        Drugi warunek nie musi sprawdzać `wiek >= 4`, bo do niego dochodzą tylko starsi niż 3 lata.

!!! note "Ćwiczenie 4. Suma cyfr (na ocenę dobrą)"

    Program wczytuje liczbę naturalną `n` (`0 ≤ n ≤ 10^18`) i wypisuje sumę
    jej cyfr. Dla `2027` wynik to `11`. Nie zamieniaj liczby na napis —
    użyj `%` i `//`.

    ```python
    n = int(input())
    suma = 0
    # TODO
    print(suma)
    ```

    <div class="py-konsola" data-nazwa="opp-cw4.py" data-wejscie="2027"><script type="application/json" class="py-testy">[
     {"wejscie": "2027", "wynik": "11"},
     {"wejscie": "7", "wynik": "7"},
     {"wejscie": "0", "wynik": "0"},
     {"wejscie": "999999999999999999", "wynik": "162"}
    ]</script></div>

    ??? tip "Podpowiedź 1"

        Wróć do programu liczącego cyfry z sekcji 5 — tu zamiast liczyć cyfry, dodajesz je.

    ??? tip "Podpowiedź 2"

        Ostatnia cyfra to `n % 10`. Dodaj ją do sumy, potem odetnij: `n = n // 10`.

    ??? tip "Podpowiedź 3"

        `while n > 0:` → `suma = suma + n % 10` → `n = n // 10`. Prześledź to
        w tabeli dla `n = 2027`.

!!! note "Ćwiczenie 5. Najmniejsza i największa (na ocenę bardzo dobrą)"

    Program wczytuje `k` (`1 ≤ k ≤ 100`), a potem `k` liczb całkowitych, każdą
    w osobnym wierszu. Wypisuje w jednym wierszu najmniejszą i największą
    z nich, oddzielone spacją. **Nie używaj** `min()`, `max()` ani list —
    algorytm ma pamiętać tylko bieżące minimum i maksimum.

    ```python
    k = int(input())
    # TODO
    ```

    <div class="py-konsola" data-nazwa="opp-cw5.py" data-wejscie="4&#10;7&#10;-2&#10;15&#10;3"><script type="application/json" class="py-testy">[
     {"wejscie": "4\n7\n-2\n15\n3", "wynik": "-2 15"},
     {"wejscie": "1\n5", "wynik": "5 5"},
     {"wejscie": "3\n-1\n-8\n-3", "wynik": "-8 -1"},
     {"wejscie": "5\n10\n10\n10\n10\n10", "wynik": "10 10"}
    ]</script></div>

    ??? tip "Podpowiedź 1"

        Jaką wartością zacząć minimum? Zero nie zadziała — dlaczego (spójrz na trzeci test)?

    ??? tip "Podpowiedź 2"

        Wczytaj pierwszą liczbę przed pętlą i ustaw ją jako minimum i maksimum. Pętla wczytuje pozostałe `k - 1` liczb.

    ??? tip "Podpowiedź 3"

        W pętli `for i in range(k - 1):` wczytaj `x`, potem `if x < najm: najm = x` i `if x > najw: najw = x`.
        Na końcu `print(najm, najw)`.

    W karcie pracy wyjaśnij, dlaczego minimum nie można zacząć od zera.

## Sprawdź się

<div class="quiz" markdown="0">
<script type="application/json">
[
 {
  "pytanie": "Co NIE należy do specyfikacji problemu?",
  "opcje": ["Opis danych i ich zakres", "Opis wyniku", "Nazwy zmiennych w programie", "Związek wyniku z danymi"],
  "poprawna": 2,
  "wyjasnienie": "Specyfikacja mówi, CO ma powstać z jakich danych, i nie zależy od języka ani od programisty. Nazwy zmiennych wybiera się dopiero przy pisaniu programu."
 },
 {
  "pytanie": "Która figura w schemacie blokowym oznacza warunek?",
  "opcje": ["Prostokąt", "Romb", "Równoległobok", "Owal"],
  "poprawna": 1,
  "wyjasnienie": "Z rombu wychodzą dwie strzałki: TAK i NIE. Prostokąt to obliczenie, równoległobok — wejście i wyjście, owal — start i stop."
 },
 {
  "pytanie": "Co wypisze print(17 // 5, 17 % 5)?",
  "odpowiedz": ["3 2"],
  "wyjasnienie": "17 = 3 · 5 + 2. Operator // daje iloraz całkowity (3), a % resztę (2)."
 },
 {
  "pytanie": "Użytkownik wpisuje 4. Co wypisze print(input() * 2)?",
  "opcje": ["8", "44", "Błąd", "4 4"],
  "poprawna": 1,
  "wyjasnienie": "input() zwraca napis \"4\", a napis pomnożony przez 2 to ten napis powtórzony dwa razy: \"44\". Żeby dostać 8, trzeba napisać int(input()) * 2."
 },
 {
  "pytanie": "Ile razy wykona się wnętrze pętli for i in range(2, 7)?",
  "opcje": ["7", "6", "5", "4"],
  "poprawna": 2,
  "wyjasnienie": "range(2, 7) to liczby 2, 3, 4, 5, 6 — górna granica nie jest wliczana, więc obrotów jest 7 − 2 = 5."
 },
 {
  "pytanie": "Program ma przyznawać zniżkę osobom od 65 lat. Które dane testowe są brzegowe?",
  "opcje": ["30 i 80", "64 i 65", "0 i 120", "65 i 66"],
  "poprawna": 1,
  "wyjasnienie": "Granica leży między 64 a 65 — test z obu stron wykryje pomyłkę > zamiast >=. 0 i 120 to dane skrajne, a 30 i 80 — typowe."
 },
 {
  "pytanie": "Co wypisze program: n = 345; s = 0; while n > 0: s = s + n % 10; n = n // 10; print(s)?",
  "odpowiedz": ["12"],
  "wyjasnienie": "Pętla dodaje kolejne cyfry od końca: 5, 4, 3 — razem 12. Po trzecim obrocie n = 0 i pętla się kończy."
 },
 {
  "pytanie": "Która cecha algorytmu mówi, że każdy wykonawca w każdym kroku wie, co zrobić?",
  "opcje": ["Skończoność", "Jednoznaczność", "Poprawność", "Ogólność"],
  "poprawna": 1,
  "wyjasnienie": "Jednoznaczność wyklucza kroki w rodzaju „dodaj trochę”. Skończoność mówi, że algorytm się zatrzymuje, a poprawność — że wynik zgadza się ze specyfikacją."
 }
]
</script>
</div>

## Karta pracy

Wypełnij kartę na tej stronie, a potem pobierz gotowy dokument Worda i oddaj
go przez **Zadania domowe w dzienniku VULCAN** — termin: najbliższa lekcja.
Do zrzutów ekranu wystarczy klawisz ++print-screen++ albo ++win+shift+s++.

<div class="kp-podsumowanie" data-karta="od-problemu-do-programu"></div>

<span id="karta" class="kp-kotwica"></span>

???+ karta "Rozwiń kartę pracy"

    <div class="karta-pracy" data-karta="od-problemu-do-programu"></div>

---

*Przykłady uruchomiono w Pythonie 3 w grudniu 2026 r. Okienka na stronie
używają Pyodide (Python 3.14).*

Następny temat: [Systemy liczbowe i reprezentacja danych w komputerze](systemy-liczbowe.md).
