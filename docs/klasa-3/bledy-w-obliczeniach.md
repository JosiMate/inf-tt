# Błędy w obliczeniach

!!! abstract "O tym temacie"

    **2 godziny lekcyjne** · Dział III. Algorytmy numeryczne · podstawa
    programowa **I.1, I.3, RI.2, RI.5, RI.9, RI.10, II.1, RII.2**

    W poprzednim temacie zobaczyłeś, że komputer zapisuje liczby
    rzeczywiste **w przybliżeniu**. Teraz pytanie: **jak bardzo przybliżony
    jest wynik** — i co zrobić, żeby błąd się nie rozrósł. Nauczysz się go
    mierzyć, rozpoznawać jego źródła i dobierać algorytmy tak, żeby
    zaokrąglenia nie psuły wyniku. Ta wiedza przyda się w każdym następnym
    temacie działu: wielomianach, bisekcji i metodzie Newtona.

    ??? abstract "Plan dwóch lekcji"

        | Lekcja | Sekcje | Ćwiczenia |
        | :---: | --- | --- |
        | 1 | 1. Błąd bezwzględny i względny · 2. Skąd się biorą błędy · 3. Odejmowanie bliskich liczb | 1, 2 |
        | 2 | 4. Algorytm stabilny i niestabilny · 5. Wariancja · 6. Typ ma znaczenie | 3–7, quiz, karta pracy |

??? rozgrzewka "Na rozgrzewkę — 3 minuty, bez zaglądania"

    Odpowiedz w zeszycie, zanim zaczniesz nowy temat. Odpowiedzi rozwiń
    dopiero wtedy, gdy wszyscy skończą — nie liczą się do oceny.

    1. **Z poprzedniej lekcji.** Co wypisze w Pythonie `0.1 + 0.2 == 0.3` i dlaczego?
    2. **Sprzed kilku tygodni.** W grafie krawędzie mają wagi `0.1 + 0.2` i `0.3`. Czy algorytm Dijkstry uzna obie drogi za równie krótkie?
    3. **Z dawniejszych tematów.** Rozwiąż równanie `x² − 5x + 6 = 0`.

    ??? success "Odpowiedzi"

        1. `False`. Liczby 0,1 i 0,2 nie mają skończonego rozwinięcia dwójkowego, więc `float` przechowuje ich przybliżenia; suma ma o ułamek ostatniego bitu więcej niż najbliższy `float` liczby 0,3. Dziś zapytamy, **o ile** się różnią.
        2. Nie — porównanie `0.1 + 0.2 < 0.3` jest fałszywe, a `0.1 + 0.2 > 0.3` prawdziwe, więc pierwsza droga zostanie uznana za dłuższą o ułamek rzędu 10⁻¹⁶. Dziś do tego wrócimy.
        3. Δ = 25 − 24 = 1, więc x = (5 − 1) / 2 = **2** i x = (5 + 1) / 2 = **3**. Takie równanie ze wzorów z podręcznika wyjdzie dobrze; zobaczysz, kiedy przestaje.

!!! success "Kryteria sukcesu — sprawdź się na koniec tematu"

    Po tym temacie:

    1. Obliczę błąd bezwzględny i względny przybliżenia i wyjaśnię, dlaczego błąd względny mówi więcej.
    2. Rozpoznam i nazwę źródło błędu: reprezentacji, zaokrąglenia, obcięcia albo przybliżenia.
    3. Wskażę, które odejmowanie w obliczeniach gubi cyfry znaczące, i wyjaśnię, dlaczego.
    4. Wyjaśnię różnicę między algorytmem stabilnym a niestabilnym i znajdę pierwiastki równania kwadratowego jednym i drugim.
    5. Poprawię niestabilny program, przekształcając wzór tak, żeby nie odejmował bliskich liczb.
    6. Obliczę wariancję algorytmem dwuprzebiegowym i uzasadnię, dlaczego wzór skrócony zawodzi.
    7. Zinterpretuję wpływ typu (`float`, `Decimal`, `Fraction`) na wynik i dobiorę typ do zadania.

!!! tip "Przykłady uruchomisz na tej stronie"

    Pod przykładami są okienka z Pythonem: zmień kod i kliknij **▶ Uruchom**
    (albo ++ctrl+enter++). **Zanim klikniesz, przewiduj** wynik — sprawdzisz
    go w ramce „Przewiduj, potem sprawdź wynik”. Pod ćwiczeniami są
    podpowiedzi; odsłaniaj je po kolei, dopiero gdy utkniesz. Liczby
    zmiennoprzecinkowe wypisują się tu tak jak w Pythonie na komputerze
    (`print` pokazuje najkrótszy zapis, który wraca do tej samej liczby).

## 1. Błąd bezwzględny i względny

Niech `x` oznacza wartość **dokładną**, a `x̃` jej **przybliżenie** (wynik
komputera, pomiaru, zaokrąglenia). Mamy dwie miary błędu:

```text
błąd bezwzględny   Δ = |x − x̃|
błąd względny      δ = Δ / |x|        (często podawany w procentach)
```

Błąd bezwzględny mówi, **o ile** się pomyliliśmy — w tych samych jednostkach
co wynik. Błąd względny mówi, **jaką część** wyniku stanowi pomyłka. Dlatego
dopiero on pozwala porównywać różne wielkości:

| Sytuacja | Błąd bezwzględny | Błąd względny |
| --- | --- | --- |
| 1 m pomyłki przy pomiarze działki długiej na 50 m | 1 m | 2 % |
| 1 m pomyłki przy pomiarze trasy długiej na 100 km | 1 m | 0,001 % |

Błąd bezwzględny jest ten sam, ale pomiar trasy jest nieporównanie
dokładniejszy. Gdy `x = 0`, błędu względnego **nie da się obliczyć**
(dzielenie przez zero) — zostaje tylko bezwzględny.

Sprawdź to na liczbie π przybliżonej przez 3,14 i przez 22/7. **Zanim
uruchomisz**, zgadnij: które przybliżenie jest lepsze i ile razy?

```python
import math

for przyblizenie in (3.14, 22 / 7):
    bezwzgledny = abs(math.pi - przyblizenie)
    wzgledny = bezwzgledny / abs(math.pi)
    print(przyblizenie, bezwzgledny, wzgledny)
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    3.14 0.0015926535897929917 0.0005069573828972128
    3.142857142857143 0.0012644892673496777 0.0004024994347707008
    ```

    Błąd względny wynosi około 0,051 % dla 3,14 i około 0,040 % dla 22/7.
    Lepsze jest 22/7, ale tylko o jedną piątą — nie „kilka razy”. Pamiętaj,
    że sama liczba `math.pi` też jest tylko przybliżeniem π; tutaj błąd
    ten jest o rząd 10¹³ mniejszy od badanych, więc go pomijamy.

## 2. Skąd się biorą błędy

W obliczeniach komputerowych wyróżniamy cztery źródła błędów. W jednym
programie zwykle występuje kilka naraz.

| Rodzaj błędu | Skąd się bierze | Przykład |
| --- | --- | --- |
| **reprezentacji** | liczba nie mieści się dokładnie w zapisie `float` (np. ułamek okresowy w systemie dwójkowym) | 0,1 zapisane jako 0,1000000000000000055… |
| **zaokrąglenia** | wynik działania nie mieści się w mantysie i trzeba go zaokrąglić | `1e16 + 1` daje `1e16` |
| **obcięcia** | nieskończony proces (szereg, iterację) urywamy po skończonej liczbie kroków | e ≈ 1 + 1 + 1/2 + 1/6 zamiast całego szeregu |
| **przybliżenia** | zastępujemy dokładną wartość albo wzór prostszym; metoda daje tylko przybliżony wynik | π ≈ 3,14 albo π ≈ 22/7 |

Zobacz pierwsze dwa rodzaje na własne oczy. **Przewiduj**: o ile
różni się liczba zapisana jako `0.1` od prawdziwej jednej dziesiątej?

```python
from decimal import Decimal

print(Decimal(0.1) - Decimal("0.1"))
print(1e16 + 1)
print(abs((0.1 + 0.2) - 0.3))
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    5.551115123125782702118158340E-18
    1e+16
    5.551115123125783e-17
    ```

    - Błąd reprezentacji 0,1 to około 5,6 · 10⁻¹⁸ — mały, ale niezerowy.
    - `1e16 + 1` zaokrągla się do `1e16`: powyżej 2⁵³ ≈ 9 · 10¹⁵ odstęp
      między sąsiednimi liczbami `float` wynosi już 2, więc jedynki nie widać.
    - Różnica `0.1 + 0.2` i `0.3` to około 5,6 · 10⁻¹⁷ — **to** jest odpowiedź
      na pytanie „o ile się różnią”.

Błąd **obcięcia** możesz zmierzyć, bo znasz dokładną wartość:
liczbę e wyznaczamy z szeregu `1 + 1/1! + 1/2! + 1/3! + …`, ale
dodajemy tylko kilka pierwszych wyrazów.

```python
import math

suma = 0.0
wyraz = 1.0          # 1/0!
for k in range(1, 9):
    suma += wyraz
    print(k, suma, abs(math.e - suma))
    wyraz /= k       # 1/k! z poprzedniego wyrazu
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    1 1.0 1.718281828459045
    2 2.0 0.7182818284590451
    3 2.5 0.2182818284590451
    4 2.6666666666666665 0.05161516179237857
    5 2.708333333333333 0.009948495125712054
    6 2.7166666666666663 0.0016151617923787498
    7 2.7180555555555554 0.0002262729034896438
    8 2.7182539682539684 2.7860205076724043e-05
    ```

    Błąd obcięcia maleje bardzo szybko — z każdym wyrazem kilka razy.
    Kiedy przestać? Gdy kolejny, jeszcze niedodany wyraz jest już
    mniejszy od dopuszczalnego błędu — tak właśnie zbudujesz funkcję
    w ćwiczeniu 4.

## 3. Odejmowanie bliskich liczb

Dodawanie, mnożenie i dzielenie **nie powiększają** błędu względnego
w istotny sposób. Odejmowanie dwóch bliskich liczb — owszem, i to
dramatycznie. Przykład na pięciu cyfrach znaczących:

```text
prawdziwe:   a = 12,3454    b = 12,3386    a − b = 0,0068
zapisane:    ã = 12,345     b̃ = 12,339     ã − b̃ = 0,006
```

Każda z liczb ma błąd względny około 0,003 %, a różnica — prawie **12 %**.
Pierwsze cyfry (`12,3`) w odejmowaniu **się skracają**, a zostają tylko te
ostatnie, które były najmniej pewne. Mówimy o **utracie cyfr znaczących**.

Z tego samego powodu w Pythonie:

```python
print((1 + 1e-15) - 1)
print(1e-15)
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    1.1102230246251565e-15
    1e-15
    ```

    Wynik powinien być równy 10⁻¹⁵, a jest o 11 % za duży. `1 + 1e-15`
    zaokrągliło się do najbliższej liczby `float`, a odejmowanie 1
    „odsłoniło” ten błąd.

Czasem odejmowania da się uniknąć **przekształceniem wzoru**. Weźmy
`√(x + 1) − √x` dla bardzo dużego `x`. Mnożąc i dzieląc przez sumę
pierwiastków, dostajemy

```text
√(x+1) − √x  =  ((x+1) − x) / (√(x+1) + √x)  =  1 / (√(x+1) + √x)
```

— wzór, w którym nie ma już odejmowania. Porównaj oba przy `x = 10¹⁵`;
poprawny wynik to około `1,58 · 10⁻⁸`.

```python
import math

x = 1e15
print(math.sqrt(x + 1) - math.sqrt(x))
print(1 / (math.sqrt(x + 1) + math.sqrt(x)))
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    1.862645149230957e-08
    1.5811388300841893e-08
    ```

    Pierwszy wzór daje wynik błędny o ponad 17 % — oba pierwiastki są
    bliskie 3,16 · 10⁷, a ich różnica to ledwie 1,6 · 10⁻⁸ — zaledwie
    kilka odstępów (około 3,7 · 10⁻⁹) między sąsiednimi liczbami `float`
    w tej okolicy, więc z różnicy zostają dwie, trzy cyfry znaczące.

## 4. Algorytm stabilny i niestabilny

Dwa algorytmy mogą dawać ten sam wynik w matematyce, a w komputerze —
bardzo różne.

!!! info "Stabilność algorytmu"

    Algorytm jest **stabilny**, gdy niewielkie błędy danych i zaokrąglenia
    po drodze dają w wyniku niewielki błąd. Jest **niestabilny**, gdy błędy
    po drodze **się wzmacniają** i wynik traci sens, choć na papierze
    wzór jest poprawny.

Klasyczny przykład: równanie `x² + bx + c = 0` z bardzo dużym `b`. Weźmy
`x² + 10⁸x + 1 = 0`. Pierwiastki to w przybliżeniu `−10⁸` oraz `−10⁻⁸`.
**Przewiduj**: wzory z podręcznika, czyli `x = (−b ± √Δ) / 2a` — który
pierwiastek wyjdzie źle?

```python
import math

a, b, c = 1, 1e8, 1
d = math.sqrt(b * b - 4 * a * c)
print((-b + d) / (2 * a))
print((-b - d) / (2 * a))
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    -7.450580596923828e-09
    -100000000.0
    ```

    Większy co do modułu pierwiastek jest dobry. Mniejszy ma wyjść
    `−1,0 · 10⁻⁸`, a wyszedł `−0,745 · 10⁻⁸` — błąd względny 25 %.
    Winne jest `−b + d`: `d` ≈ 10⁸ jest bliskie `b`, więc to **odejmowanie
    bliskich liczb** z sekcji 3.

Naprawa: pierwiastek, przy którym `b` i `d` mają ten sam znak, liczymy
wzorem z **dodawaniem**, a drugi — ze **wzorów Viète’a**: `x₁ · x₂ = c / a`.

```python
import math

a, b, c = 1, 1e8, 1
d = math.sqrt(b * b - 4 * a * c)
q = -(b + d) / 2 if b >= 0 else -(b - d) / 2    # b i d się dodają
print(q / a)
print(c / q)
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    -100000000.0
    -1e-08
    ```

    Teraz oba pierwiastki mają pełną dokładność. Dla łagodnych równań
    (jak `x² − 5x + 6 = 0`) oba algorytmy dają to samo — niestabilność
    ujawnia się dopiero przy skrajnych danych.

## 5. Wariancja: dwa wzory, dwa wyniki

Wariancja populacji `n` liczb o średniej `μ` to `σ² = (1/n) · Σ (xᵢ − μ)²`.
Po rozwinięciu kwadratu wychodzi **wzór skrócony**: średnia kwadratów
minus kwadrat średniej. Na papierze są równoważne. W komputerze —
sprawdź na danych zbliżonych do siebie, ale dużych: wariancja
`[10⁹ + 4, 10⁹ + 7, 10⁹ + 13, 10⁹ + 16]` to dokładnie **22,5**
(odchylenia od średniej to −6, −3, 3 i 6).

```python
dane = [1e9 + 4, 1e9 + 7, 1e9 + 13, 1e9 + 16]
n = len(dane)
srednia = sum(dane) / n

print(sum(x * x for x in dane) / n - srednia ** 2)
print(sum((x - srednia) ** 2 for x in dane) / n)
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    0.0
    22.5
    ```

    Wzór skrócony odejmuje dwie liczby rzędu 10¹⁸, które różnią się o 22,5 —
    mniej niż odstęp między sąsiednimi liczbami `float` w tym zakresie
    (128). Zostaje zero albo losowy szum. Algorytm **dwuprzebiegowy**
    (najpierw średnia, potem odchylenia) odejmuje liczby bliskie średniej
    od liczb bliskich średniej, więc ma niewielkie liczby i jest stabilny.

## 6. Typ ma znaczenie

Zamiast zmieniać algorytm, można czasem zmienić **typ liczb**. Dodajmy
`0.1` sto tysięcy razy trzema sposobami. Wynik prawdziwy to 10 000.

```python
from decimal import Decimal
from fractions import Fraction

f = 0.0
d = Decimal("0")
u = Fraction(0)
for _ in range(100_000):
    f += 0.1
    d += Decimal("0.1")
    u += Fraction(1, 10)
print(f)
print(d)
print(u)
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    10000.000000018848
    10000.0
    10000
    ```

    `float` kumuluje błąd reprezentacji z każdym dodawaniem (tu około
    2 · 10⁻¹⁰ w sumie względnego błędu). `Decimal` i `Fraction` liczą
    0,1 dokładnie — za cenę szybkości.

!!! warning "Uwaga: `sum([0.1] * 10)` nie pokaże błędu"

    Od Pythona 3.12 funkcja `sum` dodaje liczby `float` z korekcją
    błędu, więc `sum([0.1] * 10)` daje `1.0`. Błąd widać dopiero
    w **pętli** z `+=`: dziesięć dodawań `0.1` daje `0.9999999999999999`.
    Na sprawdzianie i na maturze licz więc pętlą, a nie funkcją `sum`.

Więcej cyfr nie leczy jednak niestabilnego algorytmu — tylko **odsuwa
kłopot**. Ten sam wzór klasyczny w `Decimal` (domyślnie 28 cyfr)
dla b = 10⁸ i dla b = 10³⁰:

```python
from decimal import Decimal

for wykladnik in (8, 30):
    b = Decimal(10) ** wykladnik
    d = (b * b - 4).sqrt()
    print((-b + d) / 2)
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    -1.000000000000E-8
    0E+3
    ```

    Dla b = 10⁸ klasyczny wzór w `Decimal` daje poprawny wynik — 28 cyfr
    wystarcza. Dla b = 10³⁰ wynik wynosi zero: `b² − 4` zaokrągla się do `b²`,
    a odjęcie `b` od `√(b²)` zeruje wszystko. Niestabilność wróciła,
    bo skrajnych danych zawsze można dobrać więcej.

| Typ | Co daje | Kiedy go wybrać |
| --- | --- | --- |
| `float` | szybko, 15–17 cyfr znaczących, błąd reprezentacji | obliczenia naukowe i inżynierskie — gdy wynik i tak jest przybliżony |
| `Decimal` | dowolna liczba cyfr dziesiętnych (`getcontext().prec`), dokładne ułamki dziesiętne | pieniądze, wyniki, które mają się zgadzać „co do grosza”; nie naprawia złego algorytmu |
| `Fraction` | wynik **dokładny** jako ułamek zwykły | rachunek na ułamkach; bez pierwiastków (liczby niewymierne się nie mieszczą); wolny przy długich obliczeniach |

## Najczęstsze błędy

| Objaw | Przyczyna | Co zrobić |
| --- | --- | --- |
| błąd względny wychodzi ogromny albo program kończy się `ZeroDivisionError` | dzielisz przez dokładną wartość równą 0 | gdy `x == 0`, podaj sam błąd bezwzględny |
| liczysz błąd względny jako `abs(x - x̃) / x̃` | dzielenie przez przybliżenie zamiast przez wartość dokładną | dzielisz zawsze przez **dokładną** wartość, `abs(x)` |
| mniejszy pierwiastek równania wychodzi z kilkoma poprawnymi cyframi | odejmowanie `−b + √Δ` dla dużego `b` | licz większy co do modułu wzorem z dodawaniem, mniejszy: `c / (a · x₁)` |
| wariancja wychodzi 0 albo ujemna | wzór skrócony odejmuje liczby o rzędzie 10¹⁸ | licz dwuprzebiegowo: średnia, potem średnia z `(x − μ)²` |
| `sum([0.1] * 10)` „nie ma błędu” | od Pythona 3.12 `sum` kompensuje błąd | licz pętlą z `+=` |
| `Decimal(0.1)` ma długi ogon cyfr | `Decimal` dostał już przybliżoną liczbę `float` | twórz z napisu: `Decimal("0.1")` |
| program z szeregiem nie kończy się albo kończy za wcześnie | warunek stopu z `==` albo odwrócona nierówność | pętla `while wyraz >= eps`; liczby `float` nigdy nie porównuj przez `==` |

## Ćwiczenia

Pobierz szkielet z gotowymi testami. Uzupełniasz pięć funkcji — szóste
i siódme ćwiczenie robisz w okienkach z Pythonem. **Minimum dla
wszystkich** to ćwiczenia 1–3; ćwiczenia 4 i 5 są na ocenę dobrą,
6 i 7 — na bardzo dobrą.

[:material-language-python: Szkielet z testami (.py)](../pliki/bledy-w-obliczeniach-szkielet.py){ .md-button .md-button--primary download="bledy-w-obliczeniach-szkielet.py" }

W okienku niżej ten sam szkielet jest już wczytany: uzupełniasz funkcje,
a **▶ Uruchom** wykonuje cały plik razem z testami. Okienko pamięta twój kod
tylko w tej przeglądarce — na koniec lekcji zapisz go przyciskiem
**⤓ Zapisz .py**, bo plik przyda się do karty pracy. Program działający
dłużej niż 10 sekund okienko przerywa.

<div class="py-konsola" data-plik="../../pliki/bledy-w-obliczeniach-szkielet.py"></div>

!!! note "Ćwiczenie 1. Na kartce, zanim usiądziesz do kodu"

    1. Liczbę 1/3 zapisano jako 0,333. Oblicz błąd bezwzględny i względny
       (w procentach).
    2. Zmierzono dwa odcinki: 49 cm zamiast 50 cm oraz 999 m zamiast 1 km.
       Który pomiar jest dokładniejszy? Uzasadnij błędem względnym.
    3. Dla każdej sytuacji nazwij rodzaj błędu: (a) liczba `0.1` w pamięci
       komputera; (b) e ≈ 1 + 1 + 1/2 + 1/6; (c) `1e16 + 1` daje `1e16`;
       (d) przyjęcie π ≈ 22/7 w obliczeniach.
    4. Wyjaśnij własnymi słowami różnicę między algorytmem stabilnym
       a niestabilnym i podaj jeden przykład niestabilnego.

!!! note "Ćwiczenie 2. Błąd bezwzględny i względny"

    Uzupełnij `bledy(dokladna, przyblizona)` (w szkielecie: zadanie 1).
    Funkcja zwraca **parę** (bezwzględny, względny). Gdy wartość dokładna
    wynosi 0, zamiast błędu względnego zwróć `None`.

!!! note "Ćwiczenie 3. Dwa algorytmy dla równania kwadratowego"

    Uzupełnij `pierwiastki_klasyczne` i `pierwiastki_stabilne` (w szkielecie:
    zadanie 2). Obie zwracają parę `(x1, x2)` z `|x1| ≤ |x2|`. Uruchom
    testy i w karcie pracy wyjaśnij, dlaczego dla `(1, 1e8, 1)` wyniki
    funkcji różnią się.

    ??? tip "Podpowiedź 1"

        Zacznij od `d = math.sqrt(b * b - 4 * a * c)`. Wzór klasyczny wykorzystuje `d` dwa razy — z plusem i z minusem.

    ??? tip "Podpowiedź 2"

        Dla `b ≥ 0` wzór `−(b + d) / 2` dodaje dwie liczby tego samego znaku, więc nie traci cyfr. Drugi pierwiastek to `c / q`.

    ??? tip "Podpowiedź 3"

        `q = -(b + d) / 2 if b >= 0 else -(b - d) / 2`, potem pierwiastki `q / a` i `c / q`. Na koniec uporządkuj parę według modułu: `tuple(sorted((q / a, c / q), key=abs))`.

!!! note "Ćwiczenie 4. Błąd obcięcia: liczba e z szeregu"

    Uzupełnij `e_z_szeregu(eps)` (w szkielecie: zadanie 3). Dodawaj wyrazy
    `1/k!` dla `k = 0, 1, 2, …` tak długo, jak wyraz jest **nie mniejszy
    niż `eps`**. Zwróć parę (suma, liczba dodanych wyrazów). Potem
    sprawdź, ile wyrazów trzeba, żeby błąd obcięcia spadł poniżej 10⁻¹⁰.

    ??? tip "Podpowiedź 1"

        Nie licz silni od nowa: każdy kolejny wyraz to poprzedni podzielony przez `k`.

    ??? tip "Podpowiedź 2"

        Pętla `while wyraz >= eps:` — w środku dodaj wyraz do sumy, zwiększ licznik, przelicz wyraz.

    ??? tip "Podpowiedź 3"

        `suma, k, wyraz = 0.0, 0, 1.0`; w pętli `suma += wyraz`, `k += 1`, `wyraz /= k`; na końcu `return suma, k`.

!!! note "Ćwiczenie 5. Popraw niestabilny program"

    W szkielecie funkcja `roznica_pierwiastkow(x)` (zadanie 4) liczy
    `√(x + 1) − √x` wprost. Dla małych `x` testy przechodzą, dla
    `x = 10¹⁵` — nie. Przekształć wzór, jak w sekcji 3, i popraw funkcję.
    W karcie pracy wklej poprawiony kod i napisz, co zmieniłeś i dlaczego
    to pomaga.

    ??? tip "Podpowiedź 1"

        Który wiersz odejmuje dwie liczby bliskie sobie?

    ??? tip "Podpowiedź 2"

        Pomnóż i podziel wyrażenie przez sumę `√(x + 1) + √x` — w liczniku zostanie wzór na różnicę kwadratów.

    ??? tip "Podpowiedź 3"

        `return 1 / (math.sqrt(x + 1) + math.sqrt(x))` — odejmowania już nie ma.

!!! note "Ćwiczenie 6. Wariancja bez utraty cyfr"

    Uzupełnij `wariancja_stabilna(dane)` (w szkielecie: zadanie 5). Liczysz
    **wariancję populacji, czyli dzielisz przez `n`**. Szkielet zawiera
    gotową funkcję `wariancja_skrocona` — uruchom obie dla zestawu
    `[1e9+4, 1e9+7, 1e9+13, 1e9+16]`. W karcie pracy wyjaśnij, dlaczego
    wzór skrócony zawodzi.

    ??? tip "Podpowiedź 1"

        Dwa przebiegi po danych: pierwszy liczy średnią, drugi odchylenia od niej.

    ??? tip "Podpowiedź 2"

        Wzór: średnia z kwadratów odchyleń `(x − srednia) ** 2`.

    ??? tip "Podpowiedź 3"

        `srednia = sum(dane) / len(dane)`, potem `return sum((x - srednia) ** 2 for x in dane) / len(dane)`.

!!! tip "Ćwiczenie 7. Typ ma znaczenie"

    W okienku z Pythonem (nowym, bez szkieletu):

    1. Dodaj w pętli dziesięć razy `0.1` jako `float` i jako `Decimal("0.1")`.
       Porównaj oba wyniki z `1`. Oceń wynik, używając błędu bezwzględnego.
    2. Policz `(1e16 + 1) - 1e16` dla `float` i dla `Fraction`
       (`Fraction(10**16) + 1 - Fraction(10**16)`). Skąd różnica?
    3. Dla równania `x² + 10⁸x + 1 = 0` policz wzorem klasycznym mniejszy
       pierwiastek w `Decimal` z 28 cyframi i z 8 cyframi
       (`getcontext().prec = 8`). Co się stanie?
    4. Dobierz typ do trzech zadań: suma rachunku w sklepie, symulacja
       lotu rakiety, dokładny wynik 1/3 + 1/6. Uzasadnij jednym zdaniem.

    ??? tip "Podpowiedź 1"

        `from decimal import Decimal, getcontext`; precyzję ustawiasz przez `getcontext().prec = 8`.

    ??? tip "Podpowiedź 2"

        Pierwiastek w `Decimal`: `(b * b - 4).sqrt()`, gdzie `b = Decimal(10) ** 8`.

    ??? tip "Podpowiedź 3"

        Z 8 cyframi `b * b - 4` zaokrągla się do `b * b`, więc `d == b` i `−b + d` daje 0. Niestabilny algorytm przegrywa z brakiem cyfr.

## Sprawdź się

<div class="quiz" markdown="0">
<script type="application/json">
[
  {
    "pytanie": "Liczbę 50 zapisano jako 49. Ile wynoszą błąd bezwzględny i względny?",
    "typ": "jedna",
    "opcje": ["1 i 2 %", "1 i 0,5 %", "2 % i 1", "1 i 1 %"],
    "poprawna": 0,
    "wyjasnienie": "Błąd bezwzględny to |50 − 49| = 1. Błąd względny to 1 / 50 = 0,02, czyli 2 %. Dzielimy przez wartość dokładną (50), a nie przez przybliżenie."
  },
  {
    "pytanie": "Który pomiar jest dokładniejszy: 1 m pomyłki na odcinku 50 m czy 1 m pomyłki na trasie 100 km?",
    "typ": "jedna",
    "opcje": [
      "Oba tak samo, bo błąd bezwzględny jest ten sam",
      "Pierwszy, bo odcinek jest krótszy",
      "Drugi, bo jego błąd względny jest mniejszy",
      "Nie da się porównać"
    ],
    "poprawna": 2,
    "wyjasnienie": "Porównujemy błędy względne: 1/50 = 2 % kontra 1/100 000 = 0,001 %. Błąd bezwzględny jest ten sam, ale w stosunku do mierzonej wielkości jest ogromnie mniejszy."
  },
  {
    "pytanie": "Szereg dla liczby e urwano po siedmiu wyrazach. Jakiego rodzaju błąd powstaje?",
    "typ": "jedna",
    "opcje": ["Błąd reprezentacji", "Błąd zaokrąglenia", "Błąd obcięcia", "Błąd stabilności"],
    "poprawna": 2,
    "wyjasnienie": "Nieskończony proces — szereg — urywamy po skończonej liczbie kroków; pominięty ogon to błąd obcięcia. Reprezentacji dotyczy zapis liczby w pamięci, a zaokrąglenia — wynik pojedynczego działania."
  },
  {
    "pytanie": "Dlaczego `(1 + 1e-15) - 1` nie daje `1e-15`?",
    "typ": "jedna",
    "opcje": [
      "Python źle odejmuje",
      "1 + 1e-15 zaokrągla się do najbliższej liczby float, a odejmowanie 1 odsłania ten błąd",
      "Bo 1e-15 jest za małe i Python je ignoruje",
      "Bo wynik jest ujemny"
    ],
    "poprawna": 1,
    "wyjasnienie": "Suma 1 + 1e-15 ma tylko kilka cyfr po jedynce, resztę ucina zaokrąglenie. Po odjęciu 1 zostają właśnie te niedokładne cyfry — to utrata cyfr znaczących. 1e-15 jest dużo większe niż odstęp float przy 1 (około 2,2 · 10⁻¹⁶)."
  },
  {
    "pytanie": "Dla równania x² + 10⁸x + 1 = 0 wzór z podręcznika daje źle mniejszy co do modułu pierwiastek. Dlaczego?",
    "typ": "jedna",
    "opcje": [
      "Bo Δ jest ujemna",
      "Bo −b + √Δ odejmuje dwie niemal równe liczby",
      "Bo dzielenie przez 2a jest niedokładne",
      "Bo a = 1"
    ],
    "poprawna": 1,
    "wyjasnienie": "√Δ jest prawie równe b, więc −b + √Δ odejmuje bliskie liczby i traci cyfry znaczące. Δ jest dodatnia, a dzielenie przez 2a jest bezpieczne."
  },
  {
    "pytanie": "Jak stabilnie policzyć pierwiastki równania kwadratowego przy dużym b > 0?",
    "typ": "jedna",
    "opcje": [
      "Większy co do modułu wzorem z dodawaniem, a mniejszy ze wzoru Viète'a x₂ = c / (a · x₁)",
      "Oba pierwiastki wzorem klasycznym, ale w Decimal",
      "Oba pierwiastki ze wzorem Viète'a",
      "Zaokrąglić b do 10 cyfr"
    ],
    "poprawna": 0,
    "wyjasnienie": "Wzór z dodawaniem nie gubi cyfr, a iloczyn pierwiastków c/a pozwala drugi pierwiastek obliczyć dzieleniem. Decimal o większej liczbie cyfr tylko odsuwa problem — przy jeszcze większym b wróci."
  },
  {
    "pytanie": "Dlaczego wzór skrócony na wariancję zawodzi dla danych około 10⁹, różniących się o kilka jednostek?",
    "typ": "jedna",
    "opcje": [
      "Bo dzieli się przez n zamiast przez n − 1",
      "Bo odejmuje dwie liczby rzędu 10¹⁸, które różnią się o mniej niż odstęp między sąsiednimi float",
      "Bo suma kwadratów jest zawsze ujemna",
      "Bo Python nie potrafi podnosić do kwadratu"
    ],
    "poprawna": 1,
    "wyjasnienie": "Średnia kwadratów i kwadrat średniej są prawie równe i oba wielkie, więc ich różnica ginie w zaokrągleniach. Wersja dwuprzebiegowa odejmuje liczby bliskie średniej i pracuje na małych liczbach."
  },
  {
    "pytanie": "Do rozliczenia faktur z dokładnością do grosza i wyniku, który ma się zgadzać z kalkulatorem, najlepszy będzie typ:",
    "typ": "jedna",
    "opcje": ["float", "Decimal", "math.pi", "nie ma znaczenia"],
    "poprawna": 1,
    "wyjasnienie": "Decimal zapisuje ułamki dziesiętne dokładnie, a w rozliczeniach kwoty są dziesiętne. float ma błąd reprezentacji 0,1 i kumuluje go w sumie."
  }
]
</script>
</div>

## Karta pracy

Wypełnij kartę na tej stronie, a potem pobierz gotowy dokument Worda i oddaj
go przez **Zadania domowe w dzienniku VULCAN**.

<div class="kp-podsumowanie" data-karta="bledy-w-obliczeniach"></div>

<span id="karta" class="kp-kotwica"></span>

???+ karta "Rozwiń kartę pracy"

    <div class="karta-pracy" data-karta="bledy-w-obliczeniach"></div>

---

*Liczby i wyniki programów z tej strony sprawdzono w CPythonie 3.15
w grudniu 2026 r. Kompensowane sumowanie liczb `float` w funkcji `sum`
wprowadzono w Pythonie 3.12.*

Poprzedni temat: [Reprezentacja liczb rzeczywistych w komputerze](reprezentacja-liczb.md).
