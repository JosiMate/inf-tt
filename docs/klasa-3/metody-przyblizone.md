# Metody obliczeń przybliżonych

!!! abstract "O tym temacie"

    **6 godzin lekcyjnych** · Dział III. Algorytmy numeryczne · podstawa
    programowa **I.1, I.3, RI.1, RI.2, RI.3, RI.4, RI.5, RI.6, RI.10, II.1,
    RII.2, RI+II.1f, RI+II.1g, RI+II.3a**

    Nie każde równanie da się rozwiązać wzorem. Dla `x³ − x − 2 = 0` wzoru
    nie znajdziesz w żadnej tablicy — a komputer poda rozwiązanie z dokładnością
    do dziewięciu miejsc po przecinku. Robi to **metodami przybliżonymi**:
    zaczyna od zgrubnego oszacowania i poprawia je tak długo, aż błąd jest
    mniejszy od zadanej dokładności `ε`. Poznasz dwie takie metody —
    **bisekcję** i **metodę Newtona–Raphsona** — policzysz nimi pierwiastek
    kwadratowy, porównasz je i nauczysz się dobierać metodę do problemu.

    ??? abstract "Plan sześciu lekcji"

        | Lekcja | Sekcje | Ćwiczenia |
        | :---: | --- | --- |
        | 1 | 1. Po co metody przybliżone · 2. Bisekcja „na kartce” | — |
        | 2 | 3. Bisekcja a przeszukiwanie | 1 |
        | 3 | 4. Pierwiastek kwadratowy bisekcją | 2 |
        | 4 | 5. Metoda Newtona–Raphsona | 3 |
        | 5 | 6. Kiedy Newton zawodzi · 7. Którą metodę wybrać | 5 |
        | 6 | zmienione warunki, quiz, karta pracy | 4 |

??? rozgrzewka "Na rozgrzewkę — 3 minuty, bez zaglądania"

    Odpowiedz w zeszycie, zanim zaczniesz nowy temat. Odpowiedzi rozwiń
    dopiero wtedy, gdy wszyscy skończą — nie liczą się do oceny.

    1. **Gra.** Kolega myśli o liczbie od 1 do 1000 i odpowiada tylko „za mało”, „za dużo” albo „trafione”. Ile pytań wystarczy w najgorszym razie? Jak je zadawać?
    2. **Z Reprezentacji liczb.** Szukasz `√2` i powtarzasz krok „zawęź przedział o połowę”, dopóki jego długość jest większa niż `10⁻²⁰`. Czy ta pętla kiedykolwiek się zatrzyma? Pamiętaj, że `float` ma około 16 cyfr znaczących.
    3. **Z Działu II (Grafy).** Przeszukiwanie wszerz odwiedza wierzchołki warstwami i sprawdza je wszystkie. Co musi być prawdą o danych, żeby dało się za każdym razem odrzucić połowę możliwości?

    ??? success "Odpowiedzi"

        1. **10 pytań.** Pytasz o środek: „czy jest większa od 500?”. Każda odpowiedź odrzuca połowę możliwości: 1000 → 500 → 250 → … → 1, a `2¹⁰ = 1024 ≥ 1000`. To jest idea bisekcji.
        2. **Nie zatrzyma się.** Gdy końce przedziału to dwa sąsiednie `float`-y (różnica około `2·10⁻¹⁶`), środek jest równy jednemu z nich i przedział już się nie kurczy. Dokładność `ε` nie może być mniejsza niż precyzja liczb. Zobaczysz to w sekcji 7.
        3. Dane muszą być **uporządkowane**, a pytanie musi mówić, w której połowie leży odpowiedź (jak „za mało / za dużo”). W grafie bez takiego porządku nie wiadomo, którą połowę wierzchołków pominąć. Przy bisekcji porządek daje **znak funkcji**.

!!! success "Kryteria sukcesu — sprawdź się na koniec tematu"

    Po tym temacie:

    1. Wyjaśnię, na czym polegają metody obliczeń przybliżonych: czym jest dokładność `ε`, warunek stopu i błąd przybliżenia.
    2. Wykonam bisekcję „na kartce” w tabelce i uzasadnię, dlaczego zmiana znaku funkcji ciągłej daje miejsce zerowe.
    3. Obliczę pierwiastek kwadratowy bisekcją i metodą Newtona–Raphsona oraz porównam liczbę kroków obu metod.
    4. Zaimplementuję bisekcję dla dowolnej funkcji oraz obie metody dla pierwiastka kwadratowego.
    5. Zastosuję metodę Newtona w zadaniu o zmienionych warunkach (np. pierwiastek sześcienny).
    6. Wskażę, kiedy metoda Newtona zawodzi, i napiszę wersję, która to wykrywa.
    7. Dobiorę metodę do problemu i uzasadnię wybór.

!!! tip "Przykłady uruchomisz na tej stronie"

    Pod przykładami są okienka z Pythonem: zmień kod i kliknij **▶ Uruchom**
    (albo ++ctrl+enter++). **Zanim klikniesz, przewiduj** wynik — sprawdzisz
    go w ramce „Przewiduj, potem sprawdź wynik”. Pod ćwiczeniami są
    podpowiedzi; odsłaniaj je po kolei, dopiero gdy utkniesz.

## 1. Po co metody przybliżone

Są równania, które rozwiązujesz **dokładnie**: `2x − 1 = 0` daje `x = 0,5`,
równanie kwadratowe ma wzór. Ale dla `x³ − x − 2 = 0` albo `cos x = x`
nie istnieje wzór na pierwiastek. Wtedy szukasz rozwiązania **przybliżonego**:
ciągu liczb coraz bliższych wynikowi.

Każda metoda przybliżona ma trzy części:

1. **Przybliżenie startowe** — przedział albo punkt, od którego zaczynasz.
2. **Krok poprawiający** — reguła, która z jednego przybliżenia robi lepsze.
3. **Warunek stopu** — kiedy kończysz: gdy błąd jest mniejszy od zadanej
   **dokładności `ε`** (czytaj „epsilon”).

To jest właśnie **błąd przybliżenia** z tematu „Błędy w obliczeniach”: nie
dostajesz liczby dokładnej, tylko taką, której odległość od dokładnej jest
mniejsza niż `ε`. Im mniejsze `ε`, tym więcej kroków.

!!! note "Skąd wiadomo, że miejsce zerowe istnieje"

    Jeśli funkcja `f` jest **ciągła** (jej wykres da się narysować bez
    odrywania ołówka) i na końcach przedziału `[a, b]` ma **różne znaki**,
    czyli `f(a)·f(b) < 0`, to w tym przedziale jest co najmniej jedno
    miejsce zerowe — wykres musi przeciąć oś. Sprawdź to dla `f(x) = x³ − x − 2`
    na `[1, 2]`.

```python
def f(x):
    return x**3 - x - 2

print(f(1), f(2))
print(f(1) * f(2) < 0)
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    -2 4
    True
    ```

    Na lewym końcu funkcja jest ujemna, na prawym dodatnia, więc gdzieś
    pomiędzy ma zero. **Uwaga:** założenie o ciągłości jest konieczne.
    Funkcja `1/x` ma na końcach przedziału `[−1, 1]` różne znaki, ale zera
    nie ma — „przeskakuje” przez oś w punkcie, w którym nie istnieje.

## 2. Bisekcja „na kartce”

**Bisekcja** (połowienie przedziału) to metoda wprost z gry z rozgrzewki.
Mając `[a, b]`, na którego końcach `f` ma różne znaki:

1. Weź środek `s = (a + b) / 2` i policz `f(s)`.
2. Jeśli `f(s)` ma ten sam znak co `f(a)`, miejsce zerowe leży w `[s, b]`
   — przesuń `a` na `s`. W przeciwnym razie leży w `[a, s]` — przesuń `b` na `s`.
3. Powtarzaj, dopóki `b − a > ε`. Wynik to środek ostatniego przedziału.

Dla `f(x) = x³ − x − 2` na `[1, 2]`:

| Krok | a | b | s | f(s) | Gdzie dalej |
| :---: | :---: | :---: | :---: | :---: | --- |
| 1 | 1 | 2 | 1,5 | −0,125 | `[1,5; 2]` |
| 2 | 1,5 | 2 | 1,75 | 1,6094 | `[1,5; 1,75]` |
| 3 | 1,5 | 1,75 | 1,625 | 0,6660 | `[1,5; 1,625]` |
| 4 | 1,5 | 1,625 | 1,5625 | 0,2522 | `[1,5; 1,5625]` |
| 5 | 1,5 | 1,5625 | 1,53125 | 0,0591 | `[1,5; 1,53125]` |
| 6 | 1,5 | 1,53125 | 1,515625 | −0,0341 | `[1,515625; 1,53125]` |

Po każdym kroku przedział jest **dwa razy krótszy**, a miejsce zerowe
(około `1,5214`) zawsze w nim zostaje. Ten sam algorytm w Pythonie, z licznikiem
kroków:

```python
def f(x):
    return x**3 - x - 2

a, b = 1, 2
kroki = 0
while b - a > 0.001:
    s = (a + b) / 2
    if f(a) * f(s) <= 0:
        b = s
    else:
        a = s
    kroki += 1
print(kroki, round((a + b) / 2, 3))
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    **Przewiduj:** ile kroków bisekcji potrzeba na `[1, 2]` dla `ε = 0,001`?

    ```text
    10 1.521
    ```

    Po 10 połowieniach przedział ma długość `1/2¹⁰ ≈ 0,00098 < 0,001`.
    Dłuższe `ε` oznacza mniej kroków, krótsze — więcej, ale każde
    dziesięciokrotne zmniejszenie `ε` kosztuje tylko około 3,3 kroku więcej.

## 3. Bisekcja a przeszukiwanie

Miejsce zerowe można znaleźć prościej: **przeszukiwaniem liniowym**. Idziesz
od `a` w prawo krokiem `h` i zatrzymujesz się, gdy `f` zmieni znak. Dokładność
wynosi `h`. Porównaj koszt obu sposobów dla `f(x) = x³ − x − 2`:

```python
def f(x):
    return x**3 - x - 2

h = 0.001
x = 1.0
kroki = 0
while f(x) * f(x + h) > 0:
    x += h
    kroki += 1
print(kroki, round(x, 3))
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    521 1.521
    ```

    Ten sam wynik z tą samą dokładnością, ale **521 kroków** zamiast 10.
    Przeszukiwanie liniowe kosztuje `(b − a)/ε`, bisekcja — tylko
    `log₂((b − a)/ε)`. To różnica między `n` a `log n`, taka sama jak
    w liście: **wyszukiwanie binarne** w posortowanej liście tysiąca liczb
    potrzebuje najwyżej 10 porównań, a przeglądanie po kolei — nawet 1000.

Liczbę kroków bisekcji da się przewidzieć bez uruchamiania algorytmu:

```text
liczba kroków = ⌈ log₂( (b − a) / ε ) ⌉
```

Dla `[1, 2]` i `ε = 0,001` jest to `⌈log₂ 1000⌉ = ⌈9,97⌉ = 10`. Zgadza się z
wynikiem programu.

!!! info "Bisekcja i wyszukiwanie binarne to ten sam pomysł"

    W liście posortowanej pytasz „czy szukana jest na lewo, czy na prawo od
    środka?”, a odpowiedź daje porównanie. W bisekcji pytasz o to samo,
    a odpowiedź daje **znak** `f(s)`. W obu przypadkach porządek w danych
    pozwala odrzucić połowę możliwości jednym pytaniem.

## 4. Pierwiastek kwadratowy bisekcją

`√a` to dodatnie miejsce zerowe funkcji `f(x) = x² − a`. Wystarczy więc
znaleźć przedział, na którego końcach `f` ma różne znaki. Dla `a ≥ 1`
pierwiastek leży w `[0, a]`, więc można by wziąć górny koniec równy `a`.
**Pułapka:** dla `a < 1` pierwiastek jest **większy** od `a` (`√0,25 = 0,5`),
więc ten przedział go nie zawiera. Bezpieczny wybór to `[0, max(1, a)]`.

Zobacz, co się stanie, gdy dla `a = 0,25` weźmiesz zły przedział `[0, a]`:

```python
a = 0.25
lo, hi = 0, a
kroki = 0
while hi - lo > 1e-9:
    s = (lo + hi) / 2
    if s * s < a:
        lo = s
    else:
        hi = s
    kroki += 1
print(round((lo + hi) / 2, 6), kroki)
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    0.25 28
    ```

    Program „znalazł” `0,25`, choć `√0,25 = 0,5`. Każdy środek `s` ma
    `s·s < a`, więc lewy koniec przesuwa się w prawo, aż dotrze do `hi = a`.
    Pętla się skończyła, ale wynik jest zły — **warunek stopu nie sprawdza
    poprawności założeń**. Zawsze sprawdź, czy na końcach przedziału `f` ma
    różne znaki.

Z `[0, max(1, a)]` dla `a = 2` i `ε = 10⁻⁹` dostaniesz `1,414214` po
**31 połowieniach** (`⌈log₂(2/10⁻⁹)⌉ = 31`). W ćwiczeniu 2 napiszesz tę funkcję
sam.

## 5. Metoda Newtona–Raphsona

Bisekcja jest pewna, ale wolna: zyskuje tylko **jeden bit** dokładności na
krok. **Metoda Newtona–Raphsona** (metoda stycznych) wykorzystuje więcej
informacji o funkcji — jej **pochodną** `f′`, czyli nachylenie wykresu.

Pomysł: jesteś w punkcie `x`. Zamiast funkcji `f` weź jej **styczną** w tym
punkcie i sprawdź, gdzie styczna przecina oś. To miejsce `y` jest zwykle
znacznie bliżej zera niż `x`:

```text
y = x − f(x) / f′(x)
```

Dla `f(x) = x² − a` mamy `f′(x) = 2x`, więc wzór upraszcza się do

```text
y = x − (x² − a) / (2x) = (x + a / x) / 2
```

To jest **wzór Herona** (znany od starożytności): nowe przybliżenie to
**średnia arytmetyczna** `x` i `a/x`. Jeśli `x` jest za małe, to `a/x` jest za
duże — średnia leży pośrodku. Policz `√2` z `x₀ = 1`:

```python
import math

x = 1
for krok in range(1, 5):
    x = (x + 2 / x) / 2
    print(krok, x, f"{abs(x - math.sqrt(2)):.1e}")
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    **Przewiduj:** co wypisze Newton dla `√2` po 3 krokach z `x₀ = 1`?

    ```text
    1 1.5 8.6e-02
    2 1.4166666666666665 2.5e-03
    3 1.4142156862745097 2.1e-06
    4 1.4142135623746899 1.6e-12
    ```

    Zwróć uwagę na ostatnią kolumnę: błąd to `10⁻²`, `10⁻³`, `10⁻⁶`,
    `10⁻¹²` — **liczba poprawnych cyfr mniej więcej podwaja się** z kroku
    na krok. Bisekcja dokłada jeden bit na krok, Newton podwaja liczbę cyfr.

Liczba kroków dla `ε = 10⁻⁹` (Newton kończy, gdy zmiana jest nie większa
niż `ε`; bisekcja — gdy przedział jest krótszy niż `ε`):

| `a` | Bisekcja | Newton |
| :---: | :---: | :---: |
| 2 | 31 | 5 |
| 0,25 | 30 | 6 |
| 100 | 37 | 8 |
| 1 000 000 | 50 | 15 |

Wynik wszędzie ten sam z dokładnością `ε`, ale Newton potrzebuje 3–6 razy
mniej kroków. Za to musi znać pochodną i dobrze zacząć. W ćwiczeniu 3
napiszesz obie funkcje i sam porównasz liczbę kroków.

## 6. Kiedy Newton zawodzi

Newton jest szybki, ale nie jest **gwarantowany**. Trzy typowe kłopoty:

- **Pochodna równa 0.** Styczna jest pozioma i nie przecina osi; we wzorze
  dzielisz przez zero. Dla `x² − 4` i `x₀ = 0` nie da się zrobić kroku.
- **Rozbieżność.** Dla `f(x) = arctg x` zero jest w `x = 0`, ale z dalekiego
  startu kolejne styczne wyrzucają cię **coraz dalej**.
- **Cykl.** Dla `x³ − 2x + 2` i `x₀ = 0` kolejne przybliżenia skaczą
  `0 → 1 → 0 → 1 …` i nigdy się nie zbliżają do zera.

Zobacz rozbieżność i cykl:

```python
import math

x = 1.5
for krok in range(1, 5):
    x = x - math.atan(x) * (1 + x * x)
    print(krok, round(x, 3))

print()
x = 0
for krok in range(1, 5):
    x = x - (x**3 - 2 * x + 2) / (3 * x * x - 2)
    print(krok, x)
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    1 -1.694
    2 2.321
    3 -5.114
    4 32.296

    1 1.0
    2 0.0
    3 1.0
    4 0.0
    ```

    W pierwszej serii wartości bezwzględne rosną, a w drugiej wynik skacze
    między dwiema liczbami. W obu przypadkach warunek „zmiana mniejsza niż
    `ε`” **nigdy nie zostanie spełniony**. Dlatego dobra implementacja ma
    **limit kroków `maks`** i zwraca `None` (brak wyniku), gdy go przekroczy.
    To właśnie robisz w ćwiczeniu 5.

Dla `arctg x` z `x₀ = 0,5` Newton zbiega do zera bardzo szybko. O tym, czy
zadziała, decyduje **punkt startowy** — zwykle wybiera się go z pomocą wykresu
albo najpierw zawęża bisekcją.

## 7. Którą metodę wybrać

| Cecha | Przeszukiwanie liniowe | Bisekcja | Newton–Raphson |
| --- | --- | --- | --- |
| Co trzeba znać | tylko `f` | `f` i przedział ze zmianą znaku | `f`, pochodną `f′` i punkt startowy |
| Czy zawsze działa | tak (jeśli jest zmiana znaku) | **tak**, dla funkcji ciągłej | nie — pochodna 0, rozbieżność, cykl |
| Szybkość | wolna: `(b − a)/ε` | średnia: `log₂((b − a)/ε)` | **bardzo szybka**, podwaja cyfry |
| Kiedy wybrać | prosty szkic, mały przedział | funkcja bez pochodnej lub gdy liczy się pewność | funkcja gładka z łatwą pochodną i dobrym startem |

Dobór metody uzasadniasz **własnościami problemu**, nie przyzwyczajeniem.
Przykłady: funkcja z „ostrymi załamaniami” (nieróżniczkowalna) albo bez wzoru
na pochodną → bisekcja. Pierwiastek kwadratowy w programie, który liczy go
miliony razy → Newton (wzór Herona). Funkcja z miejscem zerowym w przedziale,
ale nieznanym punktem startowym → najpierw kilka kroków bisekcji, potem Newton.

### Dokładność `ε` ma dolną granicę

Pamiętasz pytanie 2 z rozgrzewki? Sprawdź je — z limitem 200 kroków, żeby
program nie wisiał:

```python
a, b = 1.0, 2.0
kroki = 0
while b - a > 1e-20 and kroki < 200:
    s = (a + b) / 2
    if s * s < 2:
        a = s
    else:
        b = s
    kroki += 1
print(kroki, b - a)
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    200 2.220446049250313e-16
    ```

    Przedział przestaje się kurczyć, gdy `a` i `b` to sąsiednie liczby
    `float` (odległe o `2,2·10⁻¹⁶`). Bez limitu pętla trwałaby
    w nieskończoność. **Nie podawaj `ε` mniejszego niż około `10⁻¹²`** —
    dla takich liczb `float` i tak nie ma więcej cyfr.

!!! info "Zmienione warunki: `cos x = x`"

    Równanie `cos x = x` to miejsce zerowe funkcji `f(x) = cos x − x`.
    Na `[0, 1]` funkcja ma różne znaki (`f(0) = 1`, `f(1) ≈ −0,46`), więc
    bisekcja działa i daje `0,739085`. Newton z `x₀ = 1` i `f′(x) = −sin x − 1`
    dochodzi do tej samej liczby w kilku krokach. Wzoru na ten pierwiastek
    nie ma — dla takich równań istnieją właśnie metody przybliżone.

## Najczęstsze błędy

| Objaw | Przyczyna | Co zrobić |
| --- | --- | --- |
| `√0,25` wychodzi `0,25` | przedział `[0, a]` dla `a < 1` nie zawiera pierwiastka | użyj `[0, max(1, a)]` |
| bisekcja zwraca coś, choć zera nie ma | brak sprawdzenia, czy `f(a)·f(b) < 0` | na początku zwróć `None`, gdy znaki są takie same |
| bisekcja zwraca zły koniec dla funkcji malejącej | warunek `f(s) > 0` zakłada rosnącą funkcję | porównuj **znaki**: `f(a) * f(s) < 0` |
| program się nie kończy | `ε = 1e-20` (mniejsze niż precyzja `float`) albo Newton w cyklu | trzymaj `ε ≥ 1e-12`, dodaj limit kroków |
| Newton dla `√a` dzieli przez 0 | start `x₀ = 0` | zacznij od `max(1, a)` |
| liczba kroków Newtona jest „o jeden za duża” | licznik zwiększany po sprawdzeniu warunku stopu | zwiększaj licznik przy **każdym** wyliczeniu nowego `y` |
| porównanie wyniku z `1.4142135623730951` zawodzi | porównanie `float` przez `==` | porównuj po zaokrągleniu albo przez `abs(x - y) < eps` |
| Newton „zbiega” do innego zera, niż chcesz | wynik zależy od punktu startowego | zawęź przedział bisekcją i dopiero potem zacznij Newtona |

## Ćwiczenia

Pobierz szkielet z gotowymi testami. Uzupełniasz pięć funkcji.
**Minimum dla wszystkich** to ćwiczenia 1 i 2; ćwiczenia 3 i 4 są na ocenę
dobrą, ćwiczenie 5 — na bardzo dobrą.

[:material-language-python: Szkielet z testami (.py)](../pliki/metody-przyblizone-szkielet.py){ .md-button .md-button--primary download="metody-przyblizone-szkielet.py" }

W okienku niżej ten sam szkielet jest już wczytany: uzupełniasz funkcje,
a **▶ Uruchom** wykonuje cały plik razem z testami. Okienko pamięta twój kod
tylko w tej przeglądarce — na koniec lekcji zapisz go przyciskiem
**⤓ Zapisz .py**, bo plik przyda się do karty pracy. Program działający
dłużej niż 10 sekund okienko przerywa.

<div class="py-konsola" data-plik="../../pliki/metody-przyblizone-szkielet.py"></div>

!!! note "Ćwiczenie 1. Bisekcja dla dowolnej funkcji"

    Uzupełnij `bisekcja(f, a, b, eps)` (w szkielecie: zadanie 1). Funkcja
    przyjmuje inną funkcję `f` jako argument i zwraca przybliżone miejsce
    zerowe w `[a, b]`, albo `None`, gdy `f` ma na końcach ten sam znak.
    Ma działać także dla funkcji **malejącej**. Na kartce policz wcześniej
    kilka kroków dla `x³ − x − 2` na `[1, 2]` i porównaj z tabelką z sekcji 2.

    ??? tip "Podpowiedź 1"

        Najpierw `fa = f(a)` i sprawdzenie `fa * f(b) > 0` — wtedy `return None`.

    ??? tip "Podpowiedź 2"

        Pętla `while b - a > eps`: środek `s = (a + b) / 2`. Jeśli `fa * f(s) < 0`, zero jest w `[a, s]`, więc `b = s`; w przeciwnym razie `a = s` i `fa = f(s)`.

    ??? tip "Podpowiedź 3"

        Po pętli `return (a + b) / 2`. Gdy `f(s)` jest dokładnie 0, możesz od razu zwrócić `s`.

!!! note "Ćwiczenie 2. √ bisekcją"

    Uzupełnij `pierwiastek_bisekcja(a, eps)` (w szkielecie: zadanie 2).
    Zwraca parę `(wynik, liczba połowień)`. Pamiętaj o pułapce `a < 1`.
    W karcie pracy wpisz liczbę kroków dla `a = 2` i `ε = 10⁻⁹`
    i sprawdź ją wzorem `⌈log₂((b − a)/ε)⌉`.

    ??? tip "Podpowiedź 1"

        Przedział to `lo, hi = 0, max(1, a)`. Nie trzeba wołać żadnej funkcji `f` — wystarczy porównać `s * s` z `a`.

    ??? tip "Podpowiedź 2"

        Jeśli `s * s < a`, pierwiastek jest na prawo od `s`: `lo = s`. W przeciwnym razie `hi = s`.

    ??? tip "Podpowiedź 3"

        W każdym przebiegu pętli `while hi - lo > eps` zwiększ licznik o 1. Na końcu `return (lo + hi) / 2, kroki`.

!!! note "Ćwiczenie 3. √ metodą Newtona"

    Uzupełnij `pierwiastek_newton(a, eps)` (w szkielecie: zadanie 3). Zwraca
    parę `(wynik, liczba kroków)`. Ostatni test sprawdza, że Newton potrzebuje
    mniej kroków niż twoja bisekcja. W karcie pracy wpisz liczby kroków
    obu metod dla `a = 2` i `a = 100` i napisz, ile razy Newton jest szybszy.

    ??? tip "Podpowiedź 1"

        Zacznij od `x = max(1, a)` — nigdy od zera, bo dzielisz przez `x`.

    ??? tip "Podpowiedź 2"

        Nowe przybliżenie: `y = (x + a / x) / 2`. Zwiększ licznik kroków i sprawdź `abs(y - x) <= eps`.

    ??? tip "Podpowiedź 3"

        `while True:` z `return y, kroki` w środku, gdy warunek jest spełniony; w przeciwnym razie `x = y`.

!!! note "Ćwiczenie 4. Zmienione warunki: pierwiastek sześcienny"

    Uzupełnij `pierwiastek3(a, eps)` (w szkielecie: zadanie 4) — `∛a` metodą
    Newtona. To jest ta sama metoda, ale dla innej funkcji: `f(x) = x³ − a`.
    Najpierw wyprowadź na kartce wzór kroku z `y = x − f(x) / f′(x)`.
    Dodatkowo (bez testu) znajdź bisekcją i Newtonem rozwiązanie `cos x = x`.

    ??? tip "Podpowiedź 1"

        `f(x) = x³ − a`, więc `f′(x) = 3x²`.

    ??? tip "Podpowiedź 2"

        `y = x − (x³ − a) / (3x²)` upraszcza się do `y = (2x + a / x²) / 3`.

    ??? tip "Podpowiedź 3"

        Szkielet jak w ćwiczeniu 3: `x = max(1, a)`, pętla, `return y` gdy `abs(y - x) <= eps`.

!!! tip "Ćwiczenie 5. Newton dla dowolnej funkcji, który wykrywa porażkę"

    Uzupełnij `newton(f, df, x0, eps, maks)` (w szkielecie: zadanie 5). Zwraca
    wynik albo `None`, gdy pochodna jest równa 0 lub po `maks` krokach nie
    osiągnięto `ε`. W karcie pracy zapisz, co zwróciła funkcja dla `arctg x`
    z `x₀ = 0,5` i `x₀ = 1,5` oraz wyjaśnij różnicę.

    ??? tip "Podpowiedź 1"

        Pętla `for _ in range(maks)` zamiast `while True` — limit kroków dostajesz za darmo.

    ??? tip "Podpowiedź 2"

        W każdym kroku: `d = df(x)`; jeśli `d == 0`, `return None`; potem `y = x - f(x) / d`.

    ??? tip "Podpowiedź 3"

        Jeśli `abs(y - x) <= eps`, `return y`; w przeciwnym razie `x = y`. Po pętli `return None`.

## Sprawdź się

<div class="quiz" markdown="0">
<script type="application/json">
[
  {
    "pytanie": "Funkcja ciągła f ma na końcach przedziału [a, b] różne znaki. Co z tego wynika?",
    "typ": "jedna",
    "opcje": ["w przedziale jest co najmniej jedno miejsce zerowe", "w przedziale jest dokładnie jedno miejsce zerowe", "miejsca zerowego na pewno nie ma", "f jest rosnąca w całym przedziale"],
    "poprawna": 0,
    "wyjasnienie": "Wykres funkcji ciągłej nie może przeskoczyć z jednej strony osi na drugą bez przecięcia jej, więc zero istnieje. Może ich być więcej niż jedno (np. trzy), dlatego „dokładnie jedno” nie wynika z samej zmiany znaku."
  },
  {
    "pytanie": "Ile kroków bisekcji potrzeba na przedziale [1, 2], żeby jego długość była mniejsza niż 0,001?",
    "typ": "jedna",
    "opcje": ["5", "10", "100", "1000"],
    "poprawna": 1,
    "wyjasnienie": "Po k krokach przedział ma długość 1/2ᵏ. Dla k = 10 jest to 1/1024 ≈ 0,00098 < 0,001, a dla k = 9 jeszcze 1/512 > 0,001. Wzór: ⌈log₂(1/0,001)⌉ = 10."
  },
  {
    "pytanie": "Dlaczego dla √0,25 bisekcją nie wolno brać przedziału [0, a] = [0; 0,25]?",
    "typ": "jedna",
    "opcje": ["bo na końcach f(x) = x² − a ma ten sam znak i przedział nie zawiera pierwiastka 0,5", "bo 0,25 nie jest liczbą całkowitą", "bo bisekcja działa tylko dla a ≥ 1", "bo f(0) jest równe 0"],
    "poprawna": 0,
    "wyjasnienie": "Dla a < 1 jest √a > a, więc pierwiastek leży poza [0, a]; na obu końcach x² − a jest ujemne. Bezpieczny przedział to [0, max(1, a)]."
  },
  {
    "pytanie": "Jaką wartość da pierwszy krok Newtona dla √2 przy x₀ = 1 (wzór y = (x + a/x)/2)?",
    "typ": "jedna",
    "opcje": ["1,25", "1,5", "1,414", "2"],
    "poprawna": 1,
    "wyjasnienie": "y = (1 + 2/1) / 2 = 1,5. Kolejne kroki to 1,41667 i 1,41422 — błąd gwałtownie maleje."
  },
  {
    "pytanie": "Który wzór opisuje krok metody Newtona–Raphsona dla funkcji f?",
    "typ": "jedna",
    "opcje": ["y = x − f(x) / f′(x)", "y = (x + f(x)) / 2", "y = x · f′(x)", "y = x − f′(x) / f(x)"],
    "poprawna": 0,
    "wyjasnienie": "Y to miejsce, w którym styczna do wykresu w punkcie x przecina oś OX. Styczna ma nachylenie f′(x), więc trzeba przejść w poziomie o f(x)/f′(x) w stronę zera."
  },
  {
    "pytanie": "Czym metoda Newtona różni się od bisekcji dla √a?",
    "typ": "jedna",
    "opcje": ["potrzebuje zwykle znacznie mniej kroków, ale nie zawsze się udaje", "jest wolniejsza, ale zawsze się udaje", "działa tylko dla a > 100", "nie wymaga żadnego punktu startowego"],
    "poprawna": 0,
    "wyjasnienie": "Newton podwaja liczbę poprawnych cyfr w każdym kroku (dla a = 2 i ε = 10⁻⁹: 5 kroków wobec 31 w bisekcji), ale wymaga pochodnej i dobrego startu i może zawieść. Bisekcja jest wolniejsza, za to pewna."
  },
  {
    "pytanie": "Co się stanie, gdy w bisekcji dla √2 ustawisz warunek stopu b − a > 1e-20 bez limitu kroków?",
    "typ": "jedna",
    "opcje": ["pętla nigdy się nie skończy", "wynik będzie dokładniejszy o 11 cyfr", "program zgłosi błąd dzielenia przez zero", "pętla zakończy się po 67 krokach"],
    "poprawna": 0,
    "wyjasnienie": "Liczby float mają ok. 16 cyfr znaczących. Gdy a i b są sąsiednimi liczbami float (różnica ok. 2,2·10⁻¹⁶), środek jest równy jednej z nich i przedział przestaje się kurczyć, więc b − a nigdy nie spadnie poniżej 10⁻²⁰."
  },
  {
    "pytanie": "Masz funkcję ciągłą, ale bez wzoru na pochodną, i wiesz, że na końcach przedziału ma różne znaki. Której metody użyjesz?",
    "typ": "jedna",
    "opcje": ["bisekcji — nie wymaga pochodnej i jest pewna", "Newtona — jest szybsza, więc zawsze lepsza", "żadnej, bo bez pochodnej nie da się szukać zera", "przeszukiwania liniowego z krokiem 1"],
    "poprawna": 0,
    "wyjasnienie": "Bisekcja potrzebuje tylko wartości funkcji i zmiany znaku, a ciągłość gwarantuje zbieżność. Newton wymaga f′ i dobrego punktu startowego, więc tu odpada. Przeszukiwanie z krokiem 1 mogłoby w ogóle ominąć zero."
  }
]
</script>
</div>

## Karta pracy

Wypełnij kartę na tej stronie, a potem pobierz gotowy dokument Worda i oddaj
go przez **Zadania domowe w dzienniku VULCAN**.

<div class="kp-podsumowanie" data-karta="metody-przyblizone"></div>

<span id="karta" class="kp-kotwica"></span>

???+ karta "Rozwiń kartę pracy"

    <div class="karta-pracy" data-karta="metody-przyblizone"></div>

---

*Liczby i wyniki programów z tej strony sprawdzono w CPythonie 3.15
w grudniu 2026 r.*

Poprzedni temat: [Obliczanie wartości wielomianu](wartosc-wielomianu.md).
