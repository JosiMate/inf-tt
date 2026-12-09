# Obliczanie wartości wielomianu

!!! abstract "O tym temacie"

    **2 godziny lekcyjne** · Dział III. Algorytmy numeryczne · podstawa
    programowa **I.1, I.3, RI.2, RI.3, RI.4, RI.5, RI.6, RI.10, II.1, RII.2**

    Wielomiany liczysz od dawna, ale komputer liczy je **w ustalonym
    koszcie**: każde mnożenie to czas, a przy długich wielomianach czasu
    robi się dużo. Poznasz dwa algorytmy — naiwny i **schemat Hornera** —
    i policzysz, ile mnożeń potrzebuje każdy. Potem zobaczysz, że ten sam
    schemat zamienia liczby między systemami, przyspiesza potęgowanie
    i dzieli wielomian przez `(x − c)`. Przyda się w następnym temacie,
    przy metodach obliczeń przybliżonych.

    ??? abstract "Plan dwóch lekcji"

        | Lekcja | Sekcje | Ćwiczenia |
        | :---: | --- | --- |
        | 1 | 1. Wielomian i jego wartość · 2. Algorytm naiwny · 3. Schemat Hornera · 4. Porównanie kosztu | 1–3 |
        | 2 | 5. Zamiana systemów · 6. Szybkie potęgowanie · 7. Dzielenie przez (x − c) | 4–6, quiz, karta pracy |

??? rozgrzewka "Na rozgrzewkę — 3 minuty, bez zaglądania"

    Odpowiedz w zeszycie, zanim zaczniesz nowy temat. Odpowiedzi rozwiń
    dopiero wtedy, gdy wszyscy skończą — nie liczą się do oceny.

    1. **Z poprzednich lekcji (Reprezentacja liczb).** Zapisz liczbę `1,011₂` jako sumę potęg dwójki i oblicz jej wartość dziesiętną.
    2. **Sprzed kilku tygodni (Odwrotna notacja polska).** Zapisz `2x³ − 6x² + 2x − 1` w ONP na dwa sposoby: wprost (z potęgami) i w postaci `((2x − 6)x + 2)x − 1`. Który zapis ma mniej operatorów?
    3. **Z pierwszej klasy (Zamiana systemów).** Zamień `1011₂` i `2F₁₆` na system dziesiętny. Ile mnożeń zrobiłeś?

    ??? success "Odpowiedzi"

        1. `1·2⁰ + 0·2⁻¹ + 1·2⁻² + 1·2⁻³ = 1 + 0,25 + 0,125 = 1,375`. To suma wyrazów postaci „cyfra razy potęga dwójki” — czyli wartość wielomianu; dziś nauczysz się liczyć takie sumy taniej.
        2. Wprost: `2 x 3 ^ * 6 x 2 ^ * - 2 x * + 1 -` — **8** operatorów (2 potęgowania, 3 mnożenia, 2 odejmowania, 1 dodawanie). Zagnieżdżony: `2 x * 6 - x * 2 + x * 1 -` — **6** operatorów (3 mnożenia, 2 odejmowania, 1 dodawanie), bez potęgowania. Zapis zagnieżdżony jest krótszy i właśnie na nim opiera się schemat Hornera.
        3. `1011₂ = 11`, `2F₁₆ = 2·16 + 15 = 47`. Liczba mnożeń zależy od sposobu: jeśli liczysz potęgi podstawy osobno, jest ich więcej; dziś pokażemy sposób z jednym mnożeniem na cyfrę (poza pierwszą).

!!! success "Kryteria sukcesu — sprawdź się na koniec tematu"

    Po tym temacie:

    1. Wyjaśnię, na czym polega schemat Hornera, i zapiszę wielomian w postaci zagnieżdżonej.
    2. Obliczę wartość wielomianu schematem Hornera w tabelce, krok po kroku.
    3. Zaimplementuję algorytm naiwny i algorytm Hornera oraz policzę, ile mnożeń wykonują.
    4. Zamienię liczbę z systemu o dowolnej podstawie na dziesiętną schematem Hornera.
    5. Zastosuję schemat Hornera do szybkiego potęgowania i policzę, ile mnożeń oszczędzam.
    6. Podzielę wielomian przez `(x − c)` tabelką Hornera i na podstawie reszty rozstrzygnę, czy `c` jest pierwiastkiem.
    7. Dobiorę metodę (naiwną, Hornera, szybkie potęgowanie) do zadania i uzasadnię wybór.

!!! tip "Przykłady uruchomisz na tej stronie"

    Pod przykładami są okienka z Pythonem: zmień kod i kliknij **▶ Uruchom**
    (albo ++ctrl+enter++). **Zanim klikniesz, przewiduj** wynik — sprawdzisz
    go w ramce „Przewiduj, potem sprawdź wynik”. Pod ćwiczeniami są
    podpowiedzi; odsłaniaj je po kolei, dopiero gdy utkniesz.

## 1. Wielomian i jego wartość

**Wielomian stopnia n** to wyrażenie

```text
W(x) = aₙ·xⁿ + aₙ₋₁·xⁿ⁻¹ + … + a₂·x² + a₁·x + a₀        (aₙ ≠ 0)
```

Liczby `aₙ, …, a₀` to **współczynniki**. W programie zapisujemy je jako
**listę od najwyższej potęgi**:

```text
2x³ − 6x² + 2x − 1    →   [2, -6, 2, -1]       stopień = len(wsp) − 1 = 3
x⁴ − 3x² + x + 5      →   [1, 0, -3, 1, 5]     brakujące x³ ma współczynnik 0
```

Brakującej potęgi **nie wolno pominąć** — jej miejsce zajmuje zero.
Zadanie: dla danego `x` obliczyć **wartość wielomianu** `W(x)`. Dla
`W(x) = 2x³ − 6x² + 2x − 1` i `x = 3` podstaw:

```python
x = 3
print(2 * x**3 - 6 * x**2 + 2 * x - 1)     # postać ogólna
print(((2 * x - 6) * x + 2) * x - 1)       # postać zagnieżdżona
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    5
    5
    ```

    Oba zapisy to ten sam wielomian, więc dają tę samą wartość. Drugi
    zapis — **zagnieżdżony** — mnoży tylko przez `x` i nie zawiera
    żadnych potęg. Zobaczysz, dlaczego jest tańszy.

## 2. Algorytm naiwny

Najprostszy pomysł: każdy wyraz `aₖ·xᵏ` liczysz osobno, a potęgę `xᵏ`
budujesz od zera, mnożąc `x` przez siebie. Umawiamy się, że:

- `xᵏ` kosztuje **k − 1** mnożeń (`x¹ = x` jest za darmo),
- pomnożenie przez współczynnik `aₖ` to **jedno** mnożenie więcej,
- wyraz wolny `a₀` nie kosztuje nic.

Dla stopnia 3 wychodzi tak:

| Wyraz | Potęga | Razem mnożeń |
| --- | --- | :---: |
| `a₃·x³` | `x·x·x` — 2 mnożenia, plus `a₃·…` | 3 |
| `a₂·x²` | `x·x` — 1 mnożenie, plus `a₂·…` | 2 |
| `a₁·x` | bez potęgi, plus `a₁·x` | 1 |
| `a₀` | — | 0 |
| | **razem** | **6** |

Wyraz stopnia `k` kosztuje `k` mnożeń, więc całość to suma kosztów
wyrazów od `n` do 1. Przy stopniu 3 mamy 3 + 2 + 1.

??? success "Przewiduj, potem sprawdź wynik"

    **Przewiduj:** ile mnożeń zrobi algorytm naiwny dla wielomianu
    **stopnia 10**? Zgadnij, zanim rozwiniesz.

    Odpowiedź: **55**, bo 10 + 9 + 8 + … + 1 = 55. Ogólnie
    `1 + 2 + … + n = n(n + 1) / 2`, czyli rośnie jak **n²/2**. Dla stopnia
    10 to jeszcze nic strasznego; dla stopnia 1000 — pół miliona mnożeń.
    W ćwiczeniu 3 napiszesz funkcję, która to policzy.

## 3. Schemat Hornera

Wystarczy przepisać wielomian w postaci zagnieżdżonej — **wyciągać `x`
przed nawias**, aż zostaną same pierwsze potęgi:

```text
2x³ − 6x² + 2x − 1  =  ((2x − 6)x + 2)x − 1
```

Teraz każdy współczynnik dokłada **jedno** mnożenie przez `x` i jedno
dodawanie. Algorytm jest taki:

```text
b₀ = a₀             (najwyższy współczynnik)
bᵢ = bᵢ₋₁ · x + aᵢ  dla kolejnych współczynników
wartość W(x) = ostatnie b
```

Kolejne `bᵢ` zapisujemy w **tabelce Hornera**. Dla `W(x) = 2x³ − 6x² + 2x − 1`
i `x = 3`:

| współczynniki | 2 | −6 | 2 | −1 |
| --- | :---: | :---: | :---: | :---: |
| **x = 3** | 2 | 2·3 − 6 = 0 | 0·3 + 2 = 2 | 2·3 − 1 = **5** |

Każda komórka to poprzednia komórka razy `x` plus współczynnik z góry.
Wynik `W(3) = 5` zgadza się z podstawieniem z sekcji 1. Sprawdź to
„ręcznie rozpisanym” kodem:

```python
x = 3
b0 = 2
b1 = b0 * x - 6
b2 = b1 * x + 2
b3 = b2 * x - 1
print(b0, b1, b2, b3)
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    2 0 2 5
    ```

    To dokładnie wiersz z tabelki. Schemat Hornera wykonuje 3 mnożenia
    dla stopnia 3 — naiwny wykonał 6.

Teraz wielomian z brakującymi potęgami: `x²`, czyli `[1, 0, 0]`, dla
`x = 5`. **Przewiduj**, ile wyniesie ostatnie `b`.

```python
x = 5
b0 = 1
b1 = b0 * x + 0
b2 = b1 * x + 0
print(b0, b1, b2)
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    1 5 25
    ```

    Dwa zera we współczynnikach nie zmieniły schematu: mnożymy i dodajemy
    zero. Gdybyś zapomniał o zerach i wpisał `[1]`, dostałbyś zupełnie
    inny wielomian.

## 4. Porównanie kosztu

Dla wielomianu stopnia `n`:

| Stopień | Naiwnie | Horner | Ile razy mniej |
| :---: | :---: | :---: | :---: |
| 3 | 6 | 3 | 2 |
| 10 | 55 | 10 | 5,5 |
| 100 | 5 050 | 100 | ok. 50 |
| 1000 | 500 500 | 1 000 | ok. 500 |

Naiwny rośnie **kwadratowo** (`n²/2`), Horner **liniowo** (`n`). Im dłuższy
wielomian, tym większa przewaga.

!!! info "Uczciwe zastrzeżenie"

    Naiwny algorytm można poprawić: nie liczyć każdej potęgi od zera, tylko
    pamiętać `xᵏ⁻¹` i mnożyć je przez `x`. Wtedy wystarczy około `2n − 1`
    mnożeń. Horner nadal wygrywa (`n` mnożeń) i **nie potrzebuje dodatkowej
    zmiennej na potęgę**. Poza tym mniej działań to mniej zaokrągleń — a o
    ich skutkach mówiliśmy w poprzednim temacie.

## 5. Zamiana systemów liczbowych

Liczba `1011₂` to `1·2³ + 0·2² + 1·2¹ + 1·2⁰` — **wielomian w punkcie
`x = 2`**, a cyfry są jego współczynnikami. Podobnie `2F₁₆ = 2·16 + 15`:
współczynniki `2` i `15`, argument `x = 16`. Zamiana na system
dziesiętny to więc obliczenie wartości wielomianu — i można to zrobić
schematem Hornera:

| cyfry `1011₂` | 1 | 0 | 1 | 1 |
| --- | :---: | :---: | :---: | :---: |
| **x = 2** | 1 | 1·2 + 0 = 2 | 2·2 + 1 = 5 | 5·2 + 1 = **11** |

Nie liczysz żadnej potęgi dwójki — tylko mnożysz przez podstawę i dodajesz
kolejną cyfrę. Litery to cyfry większe niż 9: `A = 10, B = 11, …, F = 15`.
Sprawdź kilka zamian wbudowaną funkcją `int`; **przewiduj** wyniki:

```python
print(int("1011", 2), int("2F", 16), int("777", 8), int("1A3", 16))
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    11 47 511 419
    ```

    `2F₁₆ = 2·16 + 15 = 47`, `1A3₁₆ = 1·256 + 10·16 + 3 = 419`. Wbudowane
    `int(napis, podstawa)` robi to samo, co napiszesz w ćwiczeniu 4 —
    tam tej funkcji używać nie wolno, bo zadanie polega na zrozumieniu
    schematu.

## 6. Szybkie potęgowanie

Policzenie `a¹³` wprost to 12 mnożeń. Można taniej, jeśli zapiszesz
**wykładnik dwójkowo**: `13 = 1101₂`, czyli

```text
13 = ((1·2 + 1)·2 + 0)·2 + 1       ← schemat Hornera dla bitów wykładnika
```

Podstawienie „mnożenie przez 2 w wykładniku” → „**podnieś wynik do kwadratu**”
i „dodaj bit” → „**pomnóż przez `a`, gdy bit to 1**” daje potęgowanie.
Dla `a¹³` (bity 1, 1, 0, 1):

| bit | co robimy | wynik | mnożeń |
| :---: | --- | :---: | :---: |
| 1 | start | `a` | 0 |
| 1 | kwadrat, razy `a` | `a³` | 2 |
| 0 | kwadrat | `a⁶` | 1 |
| 1 | kwadrat, razy `a` | `a¹³` | 2 |
| | **razem** | | **5** |

Zamiast 12 mnożeń wystarczy 5. Wykładnik rośnie tak samo jak wartość
w schemacie Hornera — zobacz to na liczbach. **Przewiduj**, co wypisze
pętla:

```python
n = 13
bity = bin(n)[2:]
print(bity)
wykladnik = 1
for bit in bity[1:]:
    wykladnik = 2 * wykladnik + int(bit)
    print(bit, wykladnik)
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    1101
    1 3
    0 6
    1 13
    ```

    Wykładnik przechodzi przez 1 → 3 → 6 → 13: tyle samo kroków, ile ma
    bitów wykładnika (po pierwszym). W ćwiczeniu 5 zamiast liczyć
    wykładnik będziesz **mnożyć** wynik: „razy 2” w wykładniku to
    „kwadrat” w wyniku, „+ bit” to „razy `a`”.

Dla `n` o `k` bitach potrzeba co najwyżej `2(k − 1)` mnożeń — dla
`a¹⁰⁰⁰` jest to 14 zamiast 999. Ta metoda leży u podstaw szybkich
obliczeń w kryptografii; wbudowane `pow(a, n, m)` opiera się na tej samej idei.

## 7. Dzielenie wielomianu przez (x − c)

Tabelka Hornera robi jeszcze jedną rzecz. Podziel `W(x) = x³ − 6x² + 11x − 6`
przez `(x − 4)`, wykonując schemat dla `c = 4`:

| współczynniki | 1 | −6 | 11 | −6 |
| --- | :---: | :---: | :---: | :---: |
| **c = 4** | 1 | 1·4 − 6 = −2 | −2·4 + 11 = 3 | 3·4 − 6 = **6** |

Pierwsze trzy liczby (`1, −2, 3`) to współczynniki **ilorazu**
`x² − 2x + 3`, a ostatnia (`6`) to **reszta**. Znaczy to, że

```text
x³ − 6x² + 11x − 6  =  (x − 4)·(x² − 2x + 3) + 6
```

Ostatnie `b` to jednocześnie `W(4)` — **reszta z dzielenia przez `(x − c)`
jest równa `W(c)`** (twierdzenie o reszcie). Stąd wniosek: **`c` jest
pierwiastkiem wielomianu wtedy i tylko wtedy, gdy reszta wynosi 0**.
Sprawdź kilka punktów; **przewiduj**, które to pierwiastki:

```python
def w(x):
    return x**3 - 6 * x**2 + 11 * x - 6

for c in (1, 2, 3, 4):
    print(c, w(c))
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    1 0
    2 0
    3 0
    4 6
    ```

    Pierwiastkami są 1, 2 i 3, a `W(4) = 6` — dokładnie tyle, ile wyszło
    jako reszta. Dzieląc przez `(x − 1)` dostajesz iloraz `x² − 5x + 6`,
    który rozkłada się na `(x − 2)(x − 3)`. Zatem
    `W(x) = (x − 1)(x − 2)(x − 3)`.

Uważaj na znak: dzielnik `(x + 2)` to `(x − (−2))`, więc **`c = −2`**.

## Najczęstsze błędy

| Objaw | Przyczyna | Co zrobić |
| --- | --- | --- |
| zła wartość dla `x⁴ − 3x² + x + 5` | pominięty współczynnik 0: `[1, -3, 1, 5]` zamiast `[1, 0, -3, 1, 5]` | zapisz **wszystkie** potęgi od `n` do 0, brakujące z zerem |
| wynik odwrócony / bez sensu | lista współczynników od wyrazu wolnego, a funkcja zakłada od najwyższej potęgi | trzymaj się umowy: `wsp[0]` to najwyższa potęga |
| Horner daje wynik o jedno `x` za duży | pierwszy współczynnik też pomnożony przez `x` | zacznij od `wynik = wsp[0]` i przeglądaj dopiero `wsp[1:]` |
| nie da się policzyć mnożeń w algorytmie naiwnym | użyty `x ** k` albo `pow` — mnożenia dzieją się „w środku” | mnóż `x` w pętli: `potega *= x`, wtedy możesz je zliczyć |
| `na_dziesietny("2F", 16)` rzuca błąd | `int("F")` zamiast wartości cyfry z tablicy `CYFRY` | wartość cyfry to `CYFRY.index(znak)` |
| w `potega` wyniki rosną za szybko | mnożenie przez `a` przy każdym bicie, a nie tylko dla jedynki | `wynik *= a` tylko, gdy bit to `"1"` |
| w `potega` wynik jest zły | bity czytane od końca | czytaj od najstarszego bitu: `bin(n)[3:]` po zaczęciu od `a` |
| dzielenie przez `(x + 2)` daje złą resztę | w tabelce użyto `c = 2` | `x + 2 = x − (−2)`, więc `c = −2` |
| `podziel` zwraca iloraz razem z resztą | ostatnia wartość tabelki jest resztą, nie współczynnikiem | iloraz to `b[:-1]`, reszta to `b[-1]` |

## Ćwiczenia

Pobierz szkielet z gotowymi testami. Uzupełniasz sześć funkcji.
**Minimum dla wszystkich** to ćwiczenia 1–3; ćwiczenia 4 i 5 są na ocenę
dobrą, ćwiczenie 6 — na bardzo dobrą.

[:material-language-python: Szkielet z testami (.py)](../pliki/wartosc-wielomianu-szkielet.py){ .md-button .md-button--primary download="wartosc-wielomianu-szkielet.py" }

W okienku niżej ten sam szkielet jest już wczytany: uzupełniasz funkcje,
a **▶ Uruchom** wykonuje cały plik razem z testami. Okienko pamięta twój kod
tylko w tej przeglądarce — na koniec lekcji zapisz go przyciskiem
**⤓ Zapisz .py**, bo plik przyda się do karty pracy. Program działający
dłużej niż 10 sekund okienko przerywa.

<div class="py-konsola" data-plik="../../pliki/wartosc-wielomianu-szkielet.py"></div>

!!! note "Ćwiczenie 1. Na kartce, zanim usiądziesz do kodu"

    Dla wielomianu `W(x) = x⁴ − 3x² + x + 5`:

    1. Zapisz listę współczynników.
    2. Zapisz `W(x)` w postaci zagnieżdżonej.
    3. Oblicz `W(2)` tabelką Hornera. Sprawdź podstawieniem.
    4. Ile mnożeń zrobiłby algorytm naiwny, a ile Horner?
    5. Zapisz `3A₁₆` jako wielomian w punkcie `x = 16` i oblicz jego wartość tabelką Hornera.

!!! note "Ćwiczenie 2. Naiwnie i Hornerem"

    Uzupełnij `wartosc_naiwnie(wsp, x)` i `horner(wsp, x)` (w szkielecie:
    zadania 1 i 2). Obie zwracają wartość wielomianu; współczynniki
    są od najwyższej potęgi. W naiwnej nie używaj `**`.

    ??? tip "Podpowiedź 1"

        Stopień to `len(wsp) - 1`. Współczynnik o indeksie `i` stoi przy potędze `stopien - i`.

    ??? tip "Podpowiedź 2"

        Naiwnie: dla każdego wyrazu zacznij od `potega = 1`, zrób `k` razy `potega *= x`, dodaj `a * potega` do sumy. Horner: zacznij od `wsp[0]`.

    ??? tip "Podpowiedź 3"

        `for i, a in enumerate(wsp): k = n - i`, wewnętrzna pętla `for _ in range(k)`. Horner: `wynik = wsp[0]`, `for a in wsp[1:]: wynik = wynik * x + a`.

!!! note "Ćwiczenie 3. Ile mnożeń?"

    Uzupełnij `liczba_mnozen(stopien)` (w szkielecie: zadanie 3). Funkcja
    zwraca parę `(naiwnie, horner)` — liczbę mnożeń wg umowy z sekcji 2.
    Potem w karcie pracy wpisz wyniki dla stopni 10 i 100 i napisz, ile
    razy Horner jest tańszy dla stopnia 1000.

    ??? tip "Podpowiedź 1"

        Policz ręcznie dla stopnia 1, 2, 3: wychodzi 1, 3, 6.

    ??? tip "Podpowiedź 2"

        Wyraz stopnia `k` kosztuje `k` mnożeń, więc naiwny to suma `1 + 2 + … + stopien`.

    ??? tip "Podpowiedź 3"

        `sum(range(1, stopien + 1))`, a Horner to po prostu `stopien`.

!!! note "Ćwiczenie 4. Zamiana systemów"

    Uzupełnij `na_dziesietny(napis, podstawa)` (w szkielecie: zadanie 4)
    schematem Hornera — bez `int(napis, podstawa)`. W karcie pracy
    wpisz wynik dla `("1A3", 16)` i wskaż, ile mnożeń wykonała funkcja.

    ??? tip "Podpowiedź 1"

        Cyfry napisu to współczynniki, podstawa to `x`. Zacznij od `wynik = 0`.

    ??? tip "Podpowiedź 2"

        Dla każdej cyfry: pomnóż dotychczasowy wynik przez podstawę, dodaj wartość cyfry.

    ??? tip "Podpowiedź 3"

        `for znak in napis: wynik = wynik * podstawa + CYFRY.index(znak)`.

!!! note "Ćwiczenie 5. Szybkie potęgowanie"

    Uzupełnij `potega(a, n)` (w szkielecie: zadanie 5). Zwraca parę
    `(wynik, liczba mnożeń)`, `n ≥ 1`. Nie używaj `**` ani `pow`.
    W karcie pracy wpisz wynik dla `potega(3, 13)` i porównaj liczbę
    mnożeń z 12, które potrzebuje metoda wprost.

    ??? tip "Podpowiedź 1"

        Zacznij od `wynik = a` i `mnozenia = 0`. Bity wykładnika po pierwszym to `bin(n)[3:]`.

    ??? tip "Podpowiedź 2"

        Dla każdego bitu: podnieś wynik do kwadratu (to mnożenie). Jeśli bit to `"1"`, pomnóż jeszcze przez `a` (drugie mnożenie).

    ??? tip "Podpowiedź 3"

        `for bit in bin(n)[3:]: wynik *= wynik; mnozenia += 1`, a w `if bit == "1":` — `wynik *= a; mnozenia += 1`.

!!! tip "Ćwiczenie 6. Dzielenie i pierwiastki"

    Uzupełnij `podziel(wsp, c)` (w szkielecie: zadanie 6) — iloraz i reszta
    z dzielenia przez `(x − c)`. Potem na kartce rozłóż na czynniki
    liniowe `x³ − 7x + 6`: zgadnij pierwiastek wśród dzielników wyrazu
    wolnego, podziel, rozwiąż pozostałe równanie kwadratowe. W karcie pracy
    uzasadnij, kiedy użyjesz schematu Hornera, a kiedy zwykłego podstawienia.

    ??? tip "Podpowiedź 1"

        Tabelka Hornera dla `c` daje wszystko naraz: wartości `b` to współczynniki ilorazu, a ostatnia to reszta.

    ??? tip "Podpowiedź 2"

        `b₀ = wsp[0]`, a dalej `bᵢ = wsp[i] + c · bᵢ₋₁`. Brakującą potęgę zapisz zerem.

    ??? tip "Podpowiedź 3"

        `b = [wsp[0]]`, `for a in wsp[1:]: b.append(a + c * b[-1])`, na końcu `return b[:-1], b[-1]`.

## Sprawdź się

<div class="quiz" markdown="0">
<script type="application/json">
[
  {
    "pytanie": "Jak zapiszesz wielomian x⁴ − 3x² + x + 5 jako listę współczynników od najwyższej potęgi?",
    "typ": "jedna",
    "opcje": ["[1, -3, 1, 5]", "[1, 0, -3, 1, 5]", "[5, 1, -3, 0, 1]", "[4, -3, 2, 1, 5]"],
    "poprawna": 1,
    "wyjasnienie": "Stopień 4 daje pięć współczynników. Brakująca potęga x³ ma współczynnik 0, więc lista to [1, 0, −3, 1, 5]. Pominięcie zera zmienia wielomian."
  },
  {
    "pytanie": "Który zapis wielomianu 2x³ − 6x² + 2x − 1 jest postacią zagnieżdżoną?",
    "typ": "jedna",
    "opcje": ["((2x − 6)x + 2)x − 1", "2x·x·x − 6x·x + 2x − 1", "(2x − 6)(x + 2)(x − 1)", "2(x³ − 3x² + x) − 1"],
    "poprawna": 0,
    "wyjasnienie": "W postaci zagnieżdżonej x wyciągamy przed nawias tak długo, aż zostaną same pierwsze potęgi. Z niej wprost wynika schemat Hornera: mnożymy przez x i dodajemy kolejny współczynnik."
  },
  {
    "pytanie": "Ile mnożeń wykonuje schemat Hornera dla wielomianu stopnia 20?",
    "typ": "jedna",
    "opcje": ["20", "21", "40", "210"],
    "poprawna": 0,
    "wyjasnienie": "Na każdy współczynnik poza pierwszym przypada jedno mnożenie, czyli n = 20. Liczba 210 to koszt algorytmu naiwnego (20·21/2)."
  },
  {
    "pytanie": "Algorytm naiwny (potęgi liczone od zera) dla wielomianu stopnia 10 wykonuje:",
    "typ": "jedna",
    "opcje": ["10 mnożeń", "20 mnożeń", "55 mnożeń", "100 mnożeń"],
    "poprawna": 2,
    "wyjasnienie": "Wyraz stopnia k kosztuje k mnożeń (k − 1 na potęgę i jedno na współczynnik), więc razem 10 + 9 + … + 1 = 55. Liczba mnożeń rośnie jak n²/2."
  },
  {
    "pytanie": "Jaką wartość ma W(3) dla W(x) = 2x³ − 6x² + 2x − 1, jeśli policzysz ją tabelką Hornera?",
    "typ": "jedna",
    "opcje": ["0", "2", "5", "6"],
    "poprawna": 2,
    "wyjasnienie": "Kolejne wartości w tabelce: 2, 2·3 − 6 = 0, 0·3 + 2 = 2, 2·3 − 1 = 5. Ostatnie b to wartość wielomianu: W(3) = 5."
  },
  {
    "pytanie": "Jak zamienić 2F₁₆ na system dziesiętny schematem Hornera?",
    "typ": "jedna",
    "opcje": ["2·16 + 15 = 47", "2 + 15 = 17", "2·15 + 16 = 46", "16² + 15 = 271"],
    "poprawna": 0,
    "wyjasnienie": "Cyfry 2 i F (=15) są współczynnikami, a podstawa 16 to argument x: 2·16 + 15 = 47. Litera F oznacza cyfrę o wartości 15."
  },
  {
    "pytanie": "Ile mnożeń wykona szybkie potęgowanie dla a¹³ (13 = 1101₂)?",
    "typ": "jedna",
    "opcje": ["3", "5", "12", "13"],
    "poprawna": 1,
    "wyjasnienie": "Po pierwszym bicie zostają bity 1, 0, 1: kwadrat i razy a (2), kwadrat (1), kwadrat i razy a (2) — razem 5. Metoda wprost potrzebuje 12 mnożeń."
  },
  {
    "pytanie": "Dzielisz wielomian W(x) przez (x + 2) tabelką Hornera. Jaką liczbę c wstawiasz do tabelki i co znaczy reszta równa 0?",
    "typ": "jedna",
    "opcje": [
      "c = 2; reszta 0 oznacza, że 2 jest pierwiastkiem",
      "c = −2; reszta 0 oznacza, że −2 jest pierwiastkiem",
      "c = −2; reszta 0 oznacza, że 2 jest pierwiastkiem",
      "c = 2; reszta 0 oznacza, że −2 jest pierwiastkiem"
    ],
    "poprawna": 1,
    "wyjasnienie": "x + 2 = x − (−2), więc c = −2. Reszta z dzielenia przez (x − c) równa się W(c), więc reszta 0 znaczy W(−2) = 0, czyli −2 jest pierwiastkiem."
  }
]
</script>
</div>

## Karta pracy

Wypełnij kartę na tej stronie, a potem pobierz gotowy dokument Worda i oddaj
go przez **Zadania domowe w dzienniku VULCAN**.

<div class="kp-podsumowanie" data-karta="wartosc-wielomianu"></div>

<span id="karta" class="kp-kotwica"></span>

???+ karta "Rozwiń kartę pracy"

    <div class="karta-pracy" data-karta="wartosc-wielomianu"></div>

---

*Liczby i wyniki programów z tej strony sprawdzono w CPythonie 3.15
w grudniu 2026 r.*

Poprzedni temat: [Błędy w obliczeniach](bledy-w-obliczeniach.md).
