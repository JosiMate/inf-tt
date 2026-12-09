# Fraktale

!!! abstract "O tym temacie"

    **6 godzin lekcyjnych** · Dział III. Algorytmy numeryczne · podstawa
    programowa **I.1, I.3, RI.1, RI.2, RI.3, RI.4, RI.5, RI.6, RI.10, II.1,
    RII.2, RI+II.1j, RI+II.3b**

    Popatrz na kalafior romanesco: każda różyczka wygląda jak cały kalafior
    w miniaturze, a jej różyczki — znowu jak ona. Taki kształt to **fraktal**.
    Komputer rysuje go krótką funkcją, która **woła samą siebie** —
    rekurencją. Poznasz cztery klasyczne fraktale (zbiór Cantora, drzewo
    binarne, płatek Kocha, dywan Sierpińskiego), narysujesz je w Pythonie
    modułem `turtle` i znakami w konsoli, policzysz, ile mają odcinków,
    a na koniec zbudujesz fraktal z losowych punktów — metodą IFS
    w arkuszu kalkulacyjnym.

    ??? abstract "Plan sześciu lekcji"

        | Lekcja | Sekcje | Ćwiczenia |
        | :---: | --- | --- |
        | 1 | 1. Czym jest fraktal · 2. Rekurencja | 1 |
        | 2 | 3. Drzewo binarne | 3 |
        | 3 | 4. Krzywa i płatek Kocha | 2, 4 |
        | 4 | 5. Dywan i trójkąt Sierpińskiego | 5 |
        | 5 | 6. IFS i gra w chaos (arkusz kalkulacyjny) | 7 |
        | 6 | 7. Zmienione warunki, quiz, karta pracy | 6 |

??? rozgrzewka "Na rozgrzewkę — 3 minuty, bez zaglądania"

    Odpowiedz w zeszycie, zanim zaczniesz nowy temat. Odpowiedzi rozwiń
    dopiero wtedy, gdy wszyscy skończą — nie liczą się do oceny.

    1. **Z Działu II (Labirynt).** Program szukający wyjścia z labiryntu z nawrotami wchodzi w ślepą uliczkę i musi wrócić do ostatniego rozwidlenia. Jaka struktura danych pamięta, dokąd wracać? Co ma z nią wspólnego funkcja, która woła samą siebie?
    2. **Z Obliczania wartości wielomianu.** Szybkie potęgowanie: `a¹⁰ = (a⁵)²`, a `a⁵ = a · (a²)²`. Ile mnożeń potrzeba na `2¹⁰` tym sposobem, a ile mnożąc dwójki po kolei?
    3. **Z Reprezentacji liczb.** Obwód płatka Kocha stopnia 60 to `3a · (4/3)⁶⁰`. Czy Python policzy go w `float` dokładnie, jeśli napiszesz `3 * (4 / 3) ** 60`?

    ??? success "Odpowiedzi"

        1. **Stos.** Na stosie odkładasz kolejne rozwidlenia, a po ślepej uliczce zdejmujesz ostatnie (nawrót). Funkcja rekurencyjna robi to samo automatycznie: każde wywołanie trafia na **stos wywołań**, a po jego zakończeniu program wraca dokładnie tam, skąd je wywołał.
        2. **4 mnożenia** zamiast 9: `2² = 2·2`, `2⁴ = 2²·2²`, `2⁵ = 2⁴·2`, `2¹⁰ = 2⁵·2⁵`. To jest rekurencja — `aⁿ` liczysz z `a^(n/2)`. Zobaczysz ją w sekcji 2.
        3. **Nie.** `4/3` ma w systemie dwójkowym rozwinięcie okresowe, więc już pierwszy iloraz jest zaokrąglony, a potęgowanie powiela ten błąd. Python wypisze `94068766.9222314`, a liczba `float` najbliższa dokładnemu wynikowi to `94068766.92223172`. Lepiej liczyć na liczbach całkowitych: `3 * 4 ** 60 / 3 ** 60` — liczba boków `3 · 4⁶⁰` jest w Pythonie dokładna.

!!! success "Kryteria sukcesu — sprawdź się na koniec tematu"

    Po tym temacie:

    1. Wyjaśnię, czym jest fraktal (samopodobieństwo, stopień), i podam przykłady fraktali w przyrodzie.
    2. Opiszę, jak powstają zbiór Cantora, drzewo binarne, płatek Kocha i dywan Sierpińskiego.
    3. Wskażę w funkcji rekurencyjnej warunek końca i wywołania rekurencyjne oraz narysuję drzewo wywołań.
    4. Policzę, ile odcinków, boków albo kwadratów ma fraktal danego stopnia.
    5. Zaimplementuję fraktale danego stopnia w Pythonie: znakami w konsoli i modułem `turtle`.
    6. Zmienię algorytm fraktala w zadaniu o zmienionych warunkach (np. kwadratowa krzywa Kocha).
    7. Zbuduję fraktal metodą IFS („gra w chaos”) w arkuszu kalkulacyjnym.

!!! tip "Przykłady uruchomisz na tej stronie"

    Pod przykładami są okienka z Pythonem: zmień kod i kliknij **▶ Uruchom**
    (albo ++ctrl+enter++). **Zanim klikniesz, przewiduj** wynik — sprawdzisz
    go w ramce „Przewiduj, potem sprawdź wynik”. Okienko rysuje też
    modułem `turtle`: rysunek pojawia się pod wynikiem, gdy program się
    skończy. Pod ćwiczeniami są podpowiedzi; odsłaniaj je po kolei, dopiero
    gdy utkniesz.

## 1. Czym jest fraktal

**Fraktal** to figura, której części wyglądają jak cała figura, tylko
w mniejszej skali. Tę cechę nazywamy **samopodobieństwem**. Fraktal
matematyczny jest samopodobny „w nieskończoność”: możesz go powiększać
dowolnie długo, a wciąż zobaczysz te same kształty.

Komputer nie narysuje nieskończenie wielu szczegółów, dlatego rysuje
fraktal **danego stopnia** (poziomu). Stopień 0 to figura startowa,
a każdy następny stopień powstaje z poprzedniego przez tę samą regułę.

**Fraktale w przyrodzie** są samopodobne tylko przez kilka poziomów,
ale to wystarcza, żeby je rozpoznać:

| Przykład | Co się powtarza |
| --- | --- |
| kalafior romanesco, brokuł | różyczka wygląda jak cały kalafior |
| liść paproci | listek wygląda jak cały liść |
| drzewo, naczynia krwionośne, oskrzela w płucach | gałąź rozgałęzia się jak pień |
| błyskawica, delta rzeki | odnoga rozwidla się jak główny kanał |
| linia brzegowa, płatek śniegu | zatoczki mają zatoczki — im dokładniej mierzysz, tym dłuższy brzeg |

### Zbiór Cantora

Najprostszy fraktal. Zaczynasz od odcinka (stopień 0). Z każdego odcinka
**usuwasz środkową trzecią część** — zostają dwa krótsze odcinki
(stopień 1). Powtarzasz to z każdym z nich. Narysowany znakami `#`
(każdy wiersz to kolejny stopień):

```text
###########################
#########         #########
###   ###         ###   ###
# #   # #         # #   # #
```

**Przewiduj:** ile odcinków ma zbiór Cantora stopnia 5 i jaką część
długości startowego odcinka zajmują razem?

```python
for n in range(6):
    print(n, 2 ** n, round((2 / 3) ** n, 4))
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    0 1 1.0
    1 2 0.6667
    2 4 0.4444
    3 8 0.2963
    4 16 0.1975
    5 32 0.1317
    ```

    W każdym kroku odcinków jest **dwa razy więcej**, a ich łączna długość
    to **2/3** poprzedniej. Stopnia `n`: `2ⁿ` odcinków o łącznej długości
    `(2/3)ⁿ`. Przy rosnącym `n` odcinków jest coraz więcej, a ich długość
    dąży do zera — taki paradoks to coś typowego dla fraktali.

## 2. Rekurencja — funkcja, która woła samą siebie

Reguła „zrób to samo z każdą mniejszą częścią” w programie to
**rekurencja**: funkcja wywołuje samą siebie dla mniejszego problemu.
Każda poprawna funkcja rekurencyjna ma dwie części:

1. **Warunek końca** (przypadek bazowy) — dla najmniejszego problemu
   funkcja zwraca wynik bez wołania siebie. Przy fraktalach to stopień 0.
2. **Wywołania rekurencyjne** — dla mniejszego problemu, zwykle
   o stopniu `n − 1`.

Stopień fraktala to więc **głębokość rekurencji**. Kolejne wywołania
łatwo zobaczyć, gdy funkcja wypisuje się z wcięciem równym głębokości:

```python
def pokaz(n, wciecie=""):
    print(wciecie + "pokaz(" + str(n) + ")")
    if n == 0:
        return
    pokaz(n - 1, wciecie + "  ")
    pokaz(n - 1, wciecie + "  ")

pokaz(2)
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    pokaz(2)
      pokaz(1)
        pokaz(0)
        pokaz(0)
      pokaz(1)
        pokaz(0)
        pokaz(0)
    ```

    To jest **drzewo wywołań**: każde wywołanie (oprócz `pokaz(0)`) ma
    dwoje „dzieci”. Wywołań jest `1 + 2 + 4 = 7`, a dla `pokaz(3)` będzie
    ich `15`. Za chwilę to samo drzewo narysuje żółw — dosłownie.

Rekurencja przydaje się nie tylko do fraktali. Szybkie potęgowanie
z rozgrzewki to też funkcja, która woła samą siebie:

```python
def potega(a, n):
    if n == 0:                 # warunek końca
        return 1
    p = potega(a, n // 2)      # wywołanie rekurencyjne
    if n % 2 == 0:
        return p * p
    return p * p * a

print(potega(2, 10), potega(3, 13))
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    1024 1594323
    ```

    Tę samą potęgę policzyłeś w temacie o wielomianie **iteracyjnie**
    (pętlą po bitach wykładnika). Każdą rekurencję da się zamienić na
    pętlę, ale przy fraktalach wersja rekurencyjna jest dużo krótsza
    i wprost odpowiada regule „każda część jak całość”.

!!! warning "Rekurencja bez warunku końca"

    Jeśli zapomnisz o warunku końca, funkcja woła samą siebie bez końca,
    a stos wywołań się przepełnia. Python ma limit głębokości rekurencji
    i po jego przekroczeniu przerywa program komunikatem
    `RecursionError: maximum recursion depth exceeded`.

## 3. Drzewo binarne

**Drzewo binarne stopnia `n`** to pień, z którego wierzchołka wyrastają
dwa drzewa stopnia `n − 1` — o połowę mniejsze i odchylone o 30° w lewo
i w prawo. Drzewo stopnia 0 to nic (warunek końca).

Rysujesz je modułem `turtle`: żółw idzie naprzód (`forward`), obraca
się (`left`, `right`) i cofa (`back`). Najważniejsza zasada rysowania
rekurencyjnego: **żółw po narysowaniu części wraca tam, skąd zaczął,
i patrzy w tę samą stronę**. Tylko wtedy po narysowaniu lewej gałęzi
wiadomo, gdzie zacząć prawą.

Drzewo stopnia 2 napisane „na piechotę”, bez rekurencji:

**Przewiduj:** ile odcinków narysuje ten program i gdzie stanie żółw?

```python
import turtle

t = turtle.Turtle()
t.left(90)        # żółw patrzy w górę
t.forward(100)    # pień
t.left(30)
t.forward(50)     # lewa gałąź (drzewo stopnia 1)
t.back(50)
t.right(60)
t.forward(50)     # prawa gałąź (drzewo stopnia 1)
t.back(50)
t.left(30)        # znowu w górę
t.back(100)       # powrót na dół pnia
print(round(t.xcor()), round(t.ycor()))
turtle.done()
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    0 0
    ```

    Trzy odcinki (pień i dwie gałęzie), a żółw wrócił na dół pnia.
    Para `t.forward(50)` + `t.back(50)` występuje dwa razy i za każdym
    razem znaczy to samo: „narysuj drzewo stopnia 1”. W ćwiczeniu 3 zastąpisz te powtórzenia
    wywołaniami rekurencyjnymi i dostaniesz drzewo dowolnego stopnia.

Drzewo stopnia `n` ma `1 + 2 + 4 + … + 2ⁿ⁻¹ = 2ⁿ − 1` odcinków — tyle,
ile wywołań w drzewie wywołań z sekcji 2 (bez wywołań stopnia 0).
**Stopnia 4: 15 odcinków.**

## 4. Krzywa i płatek Kocha

**Krzywa Kocha** stopnia 0 to odcinek. Krzywą stopnia `n` dostajesz,
gdy odcinek dzielisz na trzy części, a środkową zastępujesz „daszkiem”
z dwóch takich samych odcinków (dwa boki trójkąta równobocznego).
Każdy z czterech nowych odcinków zamieniasz na krzywą stopnia `n − 1`.

Żółw rysuje stopień 1 tak: naprzód, w lewo o 60°, naprzód, w prawo
o 120°, naprzód, w lewo o 60°, naprzód.

```python
import turtle

t = turtle.Turtle()
for kat in (60, -120, 60):
    t.forward(100)
    t.left(kat)       # left z ujemnym kątem to obrót w prawo
t.forward(100)
turtle.done()
```

<div class="py-konsola"></div>

**Płatek Kocha** to trzy krzywe Kocha ułożone na bokach trójkąta
równobocznego (po każdej obrót w prawo o 120°). Policz go dla boku
trójkąta `a`:

| Stopień `n` | Liczba boków | Długość boku | Obwód |
| :---: | :---: | :---: | :---: |
| 0 | 3 | `a` | `3a` |
| 1 | 12 | `a/3` | `4a` |
| 2 | 48 | `a/9` | `16a/3` |
| `n` | `3 · 4ⁿ` | `a/3ⁿ` | `3a · (4/3)ⁿ` |

**Przewiduj:** co dzieje się z obwodem płatka, gdy stopień rośnie?

```python
for n in range(6):
    print(n, 3 * 4 ** n, round(3 * (4 / 3) ** n, 3))
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    0 3 3.0
    1 12 4.0
    2 48 5.333
    3 192 7.111
    4 768 9.481
    5 3072 12.642
    ```

    Dla `a = 1` obwód rośnie w każdym kroku o jedną trzecią — **bez
    ograniczenia**. Tymczasem płatek mieści się w kole opisanym na
    trójkącie, więc jego pole jest skończone. Nieskończenie długa linia
    wokół skończonego pola — to dlatego długość linii brzegowej zależy
    od tego, jak dokładnie ją mierzysz.

## 5. Dywan i trójkąt Sierpińskiego

**Dywan Sierpińskiego** stopnia 0 to pełny kwadrat. Dzielisz go na
3 × 3 mniejsze kwadraty i **wyrzucasz środkowy**. Z każdym z ośmiu
pozostałych robisz to samo. Dywan stopnia `n` ma więc `8ⁿ` małych
kwadratów. Stopień 1 i 2 narysowany znakami `#`:

```text
###      #########
# #      # ## ## #
###      #########
         ###   ###
         # #   # #
         ###   ###
         #########
         # ## ## #
         #########
```

**Przewiduj:** ile znaków `#` ma dywan stopnia 2? Policz z rysunku albo
ze wzoru — sprawdzisz to w ćwiczeniu 5.

??? success "Przewiduj, potem sprawdź wynik"

    `8² = 64`. Dywan stopnia 2 to 8 kopii dywanu stopnia 1, a każda ma
    8 znaków `#`. Stopnia 3: `8³ = 512` na `27 × 27 = 729` pól.

**Trójkąt Sierpińskiego** powstaje tak samo z trójkąta: łączysz środki
boków i wyrzucasz środkowy trójkąt; zostają trzy, a z każdym robisz to
samo. Ciekawostka: ten sam trójkąt pojawia się w **trójkącie Pascala**,
gdy zaznaczysz tylko liczby nieparzyste. Program niżej korzysta z tego,
że liczba w wierszu `y` i kolumnie `x` trójkąta Pascala jest nieparzysta
dokładnie wtedy, gdy `x & y == x` (bity `x` są zawarte w bitach `y`):

```python
n = 8
for y in range(n):
    print(" " * (n - y - 1) + " ".join("#" if x & y == x else " " for x in range(y + 1)))
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
           #
          # #
         #   #
        # # # #
       #       #
      # #     # #
     #   #   #   #
    # # # # # # # #
    ```

    Zmień `n` na 16 albo 32: trójkąt składa się z trzech kopii trójkąta
    o połowę mniejszego.

## 6. IFS i gra w chaos

Fraktal da się zbudować także bez rekurencji — z **losowych punktów**.
**IFS** (ang. *iterated function system*, układ odwzorowań iterowanych)
to zestaw kilku prostych przekształceń punktu `(x, y)`. Zaczynasz od
dowolnego punktu i bardzo wiele razy losujesz jedno z przekształceń,
stosujesz je i zaznaczasz nowy punkt. Po kilku tysiącach punktów
pojawia się fraktal.

**Gra w chaos** dla trójkąta Sierpińskiego ma trzy przekształcenia —
„przejdź do połowy drogi do wierzchołka A, B albo C” — dla wierzchołków
`A = (0, 0)`, `B = (1, 0)`, `C = (0,5; 1)`:

| Wylosowano | Nowe `x` | Nowe `y` |
| :---: | --- | --- |
| A | `x / 2` | `y / 2` |
| B | `(x + 1) / 2` | `y / 2` |
| C | `(x + 0,5) / 2` | `(y + 1) / 2` |

### W arkuszu kalkulacyjnym

1. W wierszu 1 wpisz nagłówki: `los`, `x`, `y`. W `B2` i `C2` wpisz `0`
   (punkt startowy).
2. W `A3` wpisz `=LOS.ZAKR(1;3)` — numer wierzchołka 1, 2 albo 3.
3. W `B3` wpisz `=JEŻELI(A3=1;B2/2;JEŻELI(A3=2;(B2+1)/2;(B2+0,5)/2))`.
4. W `C3` wpisz `=JEŻELI(A3=3;(C2+1)/2;C2/2)`.
5. Zaznacz `A3:C3` i skopiuj w dół do wiersza 3000.
6. Zaznacz kolumny `x` i `y` i wstaw **wykres punktowy** (XY) bez linii,
   z małymi znacznikami.
7. Naciśnij ++f9++ — arkusz losuje od nowa, punkty są inne, a trójkąt
   zostaje ten sam.

Każdy wiersz zależy od poprzedniego, więc arkusz robi to samo co pętla
w programie: kopiowanie formuły w dół to kolejne iteracje.

**Paproć Barnsleya** to IFS z czterema przekształceniami wybieranymi
z różnymi prawdopodobieństwami (losujesz liczbę `r` z przedziału `[0, 1)`):

| `r` | Prawd. | Nowe `x` | Nowe `y` | Co rysuje |
| --- | :---: | --- | --- | --- |
| `r < 0,01` | 1% | `0` | `0,16y` | łodygę |
| `0,01 ≤ r < 0,86` | 85% | `0,85x + 0,04y` | `−0,04x + 0,85y + 1,6` | coraz mniejsze kopie liścia |
| `0,86 ≤ r < 0,93` | 7% | `0,2x − 0,26y` | `0,23x + 0,22y + 1,6` | lewy listek |
| `r ≥ 0,93` | 7% | `−0,15x + 0,28y` | `0,26x + 0,24y + 0,44` | prawy listek |

W arkuszu w kolumnie `A` wpisz `=LOS()`, a formuły dla `x` i `y` zbuduj
z zagnieżdżonych `JEŻELI` jak wyżej. Ta sama paproć w Pythonie:

```python
import turtle, random

t = turtle.Turtle()
t.hideturtle()
t.penup()
turtle.tracer(0)      # w Thonnym: rysuj bez animacji

x, y = 0, 0
for i in range(4000):
    r = random.random()
    if r < 0.01:
        x, y = 0, 0.16 * y
    elif r < 0.86:
        x, y = 0.85 * x + 0.04 * y, -0.04 * x + 0.85 * y + 1.6
    elif r < 0.93:
        x, y = 0.2 * x - 0.26 * y, 0.23 * x + 0.22 * y + 1.6
    else:
        x, y = -0.15 * x + 0.28 * y, 0.26 * x + 0.24 * y + 0.44
    t.goto(x * 40, y * 40 - 200)
    t.dot(2, "green")

turtle.update()
turtle.done()
```

<div class="py-konsola"></div>

Zmień liczbę punktów na 400 i na 20 000. Przy małej liczbie widać tylko
chmurę punktów — fraktal wyłania się dopiero z wielu iteracji.

## 7. Zmienione warunki

Każdy fraktal z tego tematu to ta sama budowa funkcji: warunek końca
dla stopnia 0, a dla stopnia `n` — kilka wywołań stopnia `n − 1`
przedzielonych obrotami. Zmieniając liczbę wywołań, kąty albo skalę,
dostajesz nowy fraktal:

| Fraktal | Stopień 0 | Stopień `n` | Odcinków |
| --- | --- | --- | :---: |
| krzywa Kocha | odcinek `d` | 4 krzywe `d/3`, obroty 60°, −120°, 60° | `4ⁿ` |
| kwadratowa krzywa Kocha | odcinek `d` | 5 krzywych `d/3`, obroty 90°, −90°, −90°, 90° | `5ⁿ` |
| drzewo binarne | nic | pień `d`, 2 drzewa `d/2` (±30°) | `2ⁿ − 1` |
| drzewo trójdzielne | nic | pień `d`, 3 drzewa `d/2` (−40°, 0°, 40°) | `(3ⁿ − 1)/2` |

Zanim napiszesz kod nowego fraktala, narysuj na kartce stopień 1
i zapisz kolejne ruchy żółwia. Potem w miejsce każdego odcinka wstaw
wywołanie rekurencyjne.

## Najczęstsze błędy

| Objaw | Przyczyna | Co zrobić |
| --- | --- | --- |
| `RecursionError: maximum recursion depth exceeded` | brak warunku końca albo wywołanie z tym samym `n` (np. `drzewo(t, n, d / 2)`) | sprawdź `if n == 0` na początku i wywołuj z `n - 1` |
| gałęzie drzewa wyrastają z końców innych gałęzi, a nie z pnia | żółw nie wrócił na dół pnia | na końcu funkcji `t.back(d)` i obroty, które się znoszą |
| drzewo przekrzywia się z każdym poziomem | suma obrotów w funkcji różna od 0 (np. `left(30)`, `right(60)`, bez `left(30)`) | po drugiej gałęzi wróć do kierunku pnia |
| krzywa Kocha jest za długa (wychodzi poza ekran) | rekurencja z długością `d`, a nie `d / 3` | każde wywołanie stopnia `n − 1` dostaje `d / 3` |
| płatek Kocha jest „wywinięty” do środka | obroty w złą stronę (w prawo zamiast w lewo) | w krzywej daszek w lewo, między krzywymi płatka obrót w prawo o 120° |
| rysunek pojawia się dopiero po bardzo długim czasie | za duży stopień: drzewo stopnia 20 to ponad milion odcinków | zacznij od stopni 1–4; liczbę odcinków policz wzorem |
| `dywan(1)` ma wiersze różnej długości | środkowa „dziura” ma inną szerokość niż mały dywan | dziura to `" " * len(male)`, gdzie `male` to wiersz dywanu stopnia `n − 1` |
| `TypeError: can only concatenate list (not "str") to list` | sklejasz listę wierszy z napisem | sklejaj listy z listami, a napisy z napisami |
| `AttributeError` po `turtle.write` w okienku na stronie | okienko obsługuje część poleceń `turtle` | uruchom program w Thonnym albo zrezygnuj z tego polecenia |

## Ćwiczenia

Pobierz szkielet z gotowymi testami. Uzupełniasz siedem zadań.
**Minimum dla wszystkich** to ćwiczenia 1 i 2; ćwiczenia 3–6 są na ocenę
dobrą, ćwiczenie 7 i arkusz z sekcji 6 — na bardzo dobrą.

[:material-language-python: Szkielet z testami (.py)](../pliki/fraktale-szkielet.py){ .md-button .md-button--primary download="fraktale-szkielet.py" }

W okienku niżej ten sam szkielet jest już wczytany: uzupełniasz funkcje,
a **▶ Uruchom** wykonuje cały plik razem z testami. Funkcje rysujące
testuje „żółw liczący”, który nic nie rysuje, tylko liczy odcinki
i sprawdza, gdzie żółw skończył. Rysunek zobaczysz, gdy na samym dole
pliku zmienisz `RYSUJ = False` na `RYSUJ = True`. Okienko pamięta twój kod
tylko w tej przeglądarce — na koniec lekcji zapisz go przyciskiem
**⤓ Zapisz .py**, bo plik przyda się do karty pracy.

<div class="py-konsola" data-plik="../../pliki/fraktale-szkielet.py" data-nazwa="fraktale.py"></div>

!!! note "Ćwiczenie 1. Zbiór Cantora znakami"

    Uzupełnij `cantor(n)` (w szkielecie: zadanie 1). Funkcja zwraca listę
    `n + 1` napisów o szerokości `3ⁿ`: pierwszy to same `#`, a kolejne
    powstają rekurencyjnie z wierszy zbioru stopnia `n − 1`. Wypisz
    wynik pętlą `for w in cantor(3): print(w)`.

    ??? tip "Podpowiedź 1"

        Warunek końca: `if n == 0: return ["#"]`.

    ??? tip "Podpowiedź 2"

        Zacznij listę od pełnego wiersza: `wiersze = ["#" * 3 ** n]`.

    ??? tip "Podpowiedź 3"

        Dla każdego `w` z `cantor(n - 1)` dopisz `w + " " * len(w) + w`. Na końcu `return wiersze`.

!!! note "Ćwiczenie 2. Płatek Kocha w liczbach"

    Uzupełnij `boki_kocha(n)` i `obwod_kocha(n, a)` (w szkielecie:
    zadanie 2). `boki_kocha` napisz **rekurencyjnie**: płatek stopnia 0
    ma 3 boki, a każdy bok w kolejnym stopniu zamienia się w 4.
    W karcie pracy wpisz liczbę boków i obwód płatka stopnia 4 dla
    `a = 81`.

    ??? tip "Podpowiedź 1"

        Warunek końca: `if n == 0: return 3`.

    ??? tip "Podpowiedź 2"

        Wywołanie rekurencyjne: `return 4 * boki_kocha(n - 1)`.

    ??? tip "Podpowiedź 3"

        Obwód = liczba boków × długość boku: `return boki_kocha(n) * a / 3 ** n`.

!!! note "Ćwiczenie 3. Drzewo binarne"

    Uzupełnij `drzewo(t, n, d)` (w szkielecie: zadanie 3). Pierwszy
    argument to żółw — w funkcji piszesz `t.forward(d)`, `t.left(30)`
    itd. Przepisz drzewo stopnia 2 z sekcji 3, zastępując gałęzie
    wywołaniami rekurencyjnymi. Test sprawdza liczbę odcinków
    (stopnia 4 → 15) i to, czy żółw wrócił na miejsce.

    ??? tip "Podpowiedź 1"

        Warunek końca: `if n == 0: return` — drzewo stopnia 0 to nic.

    ??? tip "Podpowiedź 2"

        Pień `t.forward(d)`, potem `t.left(30)` i `drzewo(t, n - 1, d / 2)`, potem `t.right(60)` i znowu `drzewo(t, n - 1, d / 2)`.

    ??? tip "Podpowiedź 3"

        Na koniec wróć: `t.left(30)` (kierunek pnia) i `t.back(d)` (dół pnia).

!!! note "Ćwiczenie 4. Krzywa i płatek Kocha"

    Uzupełnij `koch(t, n, d)` i `platek(t, n, d)` (w szkielecie:
    zadanie 4). Krzywa stopnia 3 ma 64 odcinki, a żółw kończy w odległości
    `d` od startu, patrząc w tę samą stronę. Płatek stopnia 2 ma
    48 odcinków i kończy się tam, gdzie się zaczął.

    ??? tip "Podpowiedź 1"

        Stopień 0: `t.forward(d)` i `return`. Porównaj z programem z sekcji 4 — w miejscu każdego `t.forward(100)` będzie wywołanie rekurencyjne.

    ??? tip "Podpowiedź 2"

        Cztery wywołania `koch(t, n - 1, d / 3)`, a między nimi `t.left(60)`, `t.right(120)`, `t.left(60)`.

    ??? tip "Podpowiedź 3"

        `platek`: pętla `for _ in range(3):` z `koch(t, n, d)` i `t.right(120)`.

!!! note "Ćwiczenie 5. Dywan Sierpińskiego znakami"

    Uzupełnij `dywan(n)` (w szkielecie: zadanie 5). Funkcja zwraca listę
    `3ⁿ` napisów. Dywan stopnia `n` to 3 × 3 kopie dywanu stopnia `n − 1`
    z pustym środkiem. Wypisz `dywan(3)` i porównaj z rysunkiem
    z sekcji 5.

    ??? tip "Podpowiedź 1"

        Warunek końca: `if n == 0: return ["#"]`. Potem `male = dywan(n - 1)`.

    ??? tip "Podpowiedź 2"

        Górna i dolna trzecia część: każdy wiersz `w` z `male` powtórzony 3 razy (`w * 3`). Środkowa: `w + dziura + w`, gdzie `dziura = " " * len(male)`.

    ??? tip "Podpowiedź 3"

        `gora = [w * 3 for w in male]`, `srodek = [w + dziura + w for w in male]`, `return gora + srodek + gora`.

!!! note "Ćwiczenie 6. Zmienione warunki: kwadratowa krzywa Kocha"

    Uzupełnij `koch_kwadratowy(t, n, d)` (w szkielecie: zadanie 6). Zamiast
    trójkątnego daszka środkowa część to **kwadratowa wypustka**: pięć
    odcinków `d/3` z obrotami w lewo 90°, w prawo 90°, w prawo 90°,
    w lewo 90°. Najpierw narysuj stopień 1 na kartce. W karcie pracy
    opisz też swój własny fraktal (np. drzewo trójdzielne z sekcji 7).

    ??? tip "Podpowiedź 1"

        Budowa jak w `koch`: stopień 0 to `t.forward(d)`, stopień `n` to pięć wywołań `koch_kwadratowy(t, n - 1, d / 3)`.

    ??? tip "Podpowiedź 2"

        Kąty zapisz w krotce `(90, -90, -90, 90)` — `t.left(-90)` to obrót w prawo.

    ??? tip "Podpowiedź 3"

        `for kat in (90, -90, -90, 90):` wywołanie i `t.left(kat)`; po pętli jeszcze jedno, piąte wywołanie.

!!! tip "Ćwiczenie 7. Gra w chaos w Pythonie"

    Uzupełnij `ifs_krok(punkt, nr)` i `gra_w_chaos(n, los)` (w szkielecie:
    zadanie 7) według tabeli z sekcji 6 (wierzchołki są w liście
    `WIERZCHOLKI`, numerowane od 0). Argument `los` to funkcja, która
    zwraca numer wierzchołka — w programie `lambda: random.randint(0, 2)`.
    Narysuj 3000 punktów żółwiem (`t.goto`, `t.dot`) jak paproć
    w sekcji 6, a potem zbuduj ten sam fraktal w arkuszu.

    ??? tip "Podpowiedź 1"

        `x, y = punkt` i `wx, wy = WIERZCHOLKI[nr]` — rozpakowanie par.

    ??? tip "Podpowiedź 2"

        `ifs_krok` zwraca środek odcinka: `((x + wx) / 2, (y + wy) / 2)`.

    ??? tip "Podpowiedź 3"

        `gra_w_chaos`: `p = (0, 0)`, pusta lista, w pętli `p = ifs_krok(p, los())` i `append(p)`. Punktu startowego nie dopisuj.

## Sprawdź się

<div class="quiz" markdown="0">
<script type="application/json">
[
  {
    "pytanie": "Która cecha odróżnia fraktal od zwykłej figury?",
    "opcje": ["ma nieskończenie wiele boków", "jego części wyglądają jak cała figura w mniejszej skali", "da się go narysować tylko komputerem", "zawsze jest zbudowany z trójkątów"],
    "poprawna": 1,
    "wyjasnienie": "To samopodobieństwo. Okrąg też można przybliżać wielokątem o wielu bokach, a nie jest fraktalem; fraktale występują w przyrodzie (romanesco, paproć) i bywają zbudowane z odcinków, kwadratów albo punktów."
  },
  {
    "pytanie": "Który przykład z przyrody NIE jest strukturą fraktalną?",
    "opcje": ["oskrzela w płucach", "kalafior romanesco", "kryształ soli kuchennej (sześcian)", "liść paproci"],
    "poprawna": 2,
    "wyjasnienie": "Sześcian soli nie składa się z mniejszych kopii samego siebie widocznych gołym okiem. Oskrzela rozgałęziają się jak całe drzewo oskrzeli, różyczka romanesco wygląda jak cały kalafior, listek paproci — jak cały liść."
  },
  {
    "pytanie": "Ile odcinków ma zbiór Cantora stopnia 4 (w ostatnim wierszu)?",
    "opcje": ["8", "12", "81", "16"],
    "poprawna": 3,
    "wyjasnienie": "Z każdego odcinka powstają dwa, więc stopnia n jest 2ⁿ odcinków: 2⁴ = 16. Liczba 81 = 3⁴ to szerokość wiersza w znakach."
  },
  {
    "pytanie": "Funkcja drzewo(t, n, d) rysuje pień, woła drzewo(t, n - 1, d / 2) dla obu gałęzi i wraca na dół pnia, ale kończy się błędem RecursionError: maximum recursion depth exceeded. Czego jej brakuje?",
    "opcje": ["warunku końca, np. if n == 0: return", "instrukcji import turtle wewnątrz funkcji", "zmniejszania długości d", "drugiego wywołania rekurencyjnego"],
    "poprawna": 0,
    "wyjasnienie": "Bez warunku końca n maleje do −1, −2, … i funkcja woła siebie bez końca, aż przepełni się stos wywołań. Długość d jest zmniejszana, a wywołania są dwa."
  },
  {
    "pytanie": "Ile odcinków ma drzewo binarne stopnia 5 (stopień 0 to nic, stopień 1 to sam pień)?",
    "opcje": ["32", "31", "10", "63"],
    "poprawna": 1,
    "wyjasnienie": "1 + 2 + 4 + 8 + 16 = 2⁵ − 1 = 31. Stopnia 4 jest 15, a każdy wyższy stopień dodaje tyle nowych gałęzi, ile było wszystkich odcinków plus jeden."
  },
  {
    "pytanie": "Dlaczego funkcja rysująca drzewo musi na końcu zrobić t.back(d) i obrócić żółwia do kierunku pnia?",
    "opcje": ["bo inaczej turtle zgłosi błąd", "żeby rysunek był szybszy", "żeby wywołujący wiedział, gdzie jest żółw, i mógł narysować drugą gałąź z tego samego miejsca", "żeby liczba odcinków była parzysta"],
    "poprawna": 2,
    "wyjasnienie": "Każde wywołanie zostawia żółwia tam, gdzie go zastało. Dzięki temu po narysowaniu lewego poddrzewa wystarczy obrót o 60°, żeby zacząć prawe z tego samego wierzchołka pnia."
  },
  {
    "pytanie": "Ile boków ma płatek Kocha stopnia 3?",
    "opcje": ["64", "81", "36", "192"],
    "poprawna": 3,
    "wyjasnienie": "3 · 4ⁿ = 3 · 64 = 192. Liczba 64 = 4³ to odcinki jednej krzywej Kocha stopnia 3, a płatek ma trzy takie krzywe."
  },
  {
    "pytanie": "Co dzieje się z obwodem płatka Kocha, gdy stopień rośnie?",
    "opcje": ["rośnie bez ograniczenia, choć pole płatka jest skończone", "maleje do zera", "nie zmienia się", "rośnie, ale nigdy nie przekroczy dwukrotności obwodu trójkąta"],
    "poprawna": 0,
    "wyjasnienie": "W każdym kroku obwód mnoży się przez 4/3, więc (4/3)ⁿ rośnie nieograniczenie. Płatek mieści się jednak w kole opisanym na trójkącie, więc pole jest skończone."
  },
  {
    "pytanie": "Ile znaków # ma dywan Sierpińskiego stopnia 2 narysowany na polu 9 × 9?",
    "opcje": ["81", "72", "64", "48"],
    "poprawna": 2,
    "wyjasnienie": "Z 9 kwadratów zostaje 8, więc stopnia n jest 8ⁿ kwadratów: 8² = 64. Pozostałe 17 pól to środkowa dziura 3 × 3 i 8 małych dziurek."
  },
  {
    "pytanie": "W grze w chaos dla wierzchołków A = (0, 0), B = (1, 0), C = (0,5; 1) wylosowano B. Dokąd przejdzie punkt (0,5; 0,5)?",
    "opcje": ["(1; 0)", "(0,75; 0,25)", "(0,25; 0,25)", "(0,75; 0,75)"],
    "poprawna": 1,
    "wyjasnienie": "Nowy punkt to środek odcinka między punktem a wierzchołkiem B: ((0,5 + 1)/2; (0,5 + 0)/2) = (0,75; 0,25)."
  },
  {
    "pytanie": "Którą formułą w arkuszu wylosujesz numer przekształcenia 1, 2 albo 3 w grze w chaos?",
    "opcje": ["=LOS()", "=ZAOKR(LOS();3)", "=LOS()*3", "=LOS.ZAKR(1;3)"],
    "poprawna": 3,
    "wyjasnienie": "LOS.ZAKR(1;3) zwraca losową liczbę całkowitą od 1 do 3. LOS() daje liczbę z przedziału [0, 1) — przydaje się w paproci Barnsleya, gdzie przekształcenia mają różne prawdopodobieństwa."
  }
]
</script>
</div>

## Karta pracy

Wypełnij kartę na tej stronie, a potem pobierz gotowy dokument Worda i oddaj
go przez **Zadania domowe w dzienniku VULCAN**.

<div class="kp-podsumowanie" data-karta="fraktale"></div>

<span id="karta" class="kp-kotwica"></span>

???+ karta "Rozwiń kartę pracy"

    <div class="karta-pracy" data-karta="fraktale"></div>

---

*Liczby i wyniki programów z tej strony sprawdzono w CPythonie 3.14
w grudniu 2026 r.*

Poprzedni temat: [Metody obliczeń przybliżonych](metody-przyblizone.md).
