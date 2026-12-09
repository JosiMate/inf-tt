# Wiesz, umiesz, zdasz — podsumowanie działu III

!!! abstract "O tym sprawdzianie"

    **2 godziny lekcyjne** — godzina powtórki i godzina pracy klasowej ·
    Dział III. Algorytmy numeryczne · podstawa programowa **I.1, I.2a, I.3,
    RI.1, RI.2, RI.3, RI.4, RI.5, RI.6, RI.7, RI.8, RI.9, RI.10, II.1, RII.1,
    RII.2, RI+II.1f, RI+II.1g, RI+II.1j, RI+II.2b, RI+II.3a, RI+II.3b**

    Termin pracy klasowej podam na lekcji i w dzienniku — co najmniej tydzień
    wcześniej. Forma: **praca praktyczna przy komputerze** — piszesz programy
    w Pythonie, a odpowiedzi wpisujesz w arkuszu na stronie sprawdzianów.

    Ta strona jest po to, żebyś wiedział dokładnie, czego się spodziewać —
    i żebyś miał materiał do powtórki w jednym miejscu, zamiast przeglądać
    pięć tematów po kolei.

    ??? abstract "Plan dwóch lekcji"

        | Lekcja | Co robimy | Na tej stronie |
        | :---: | --- | --- |
        | 1 | powtórka: reprezentacja, błędy, Horner, bisekcja i Newton, fraktale; próba z plikiem startowym | pigułka 1–5, zadania powtórkowe, quiz, lista kontrolna |
        | 2 | praca klasowa | — |

??? rozgrzewka "Na rozgrzewkę — 3 minuty, bez zaglądania"

    Odpowiedz w zeszycie, zanim zaczniesz powtórkę. Odpowiedzi rozwiń
    dopiero wtedy, gdy wszyscy skończą — nie liczą się do oceny.

    1. **Z poprzedniej lekcji.** Ile boków ma płatek Kocha stopnia 1?
    2. **Sprzed kilku tygodni.** Ile mnożeń wykonuje schemat Hornera dla wielomianu stopnia 5?
    3. **Z dawniejszych tematów.** Oblicz wyrażenie `2 3 4 * +` zapisane w ONP.

    ??? success "Odpowiedzi"

        1. **12** — każdy z trzech boków trójkąta zamienia się w 4 boki.
        2. **5** — jedno mnożenie na każdy współczynnik poza pierwszym. Algorytm naiwny potrzebuje 5 + 4 + 3 + 2 + 1 = 15.
        3. **14** — najpierw `3 4 *` = 12, potem `2 12 +`. Schemat Hornera to też „zagnieżdżanie” działań, jak w ONP.

!!! success "Po tej powtórce potrafisz"

    1. zamienić ułamek na system dwójkowy i zapisać liczbę w postaci znormalizowanej oraz w pojedynczej precyzji
    2. obliczyć błąd bezwzględny i względny, nazwać rodzaj błędu i wybrać algorytm stabilny zamiast niestabilnego
    3. obliczyć wartość wielomianu schematem Hornera i użyć go do zamiany systemów i szybkiego potęgowania
    4. znaleźć miejsce zerowe i pierwiastek kwadratowy bisekcją i metodą Newtona oraz uzasadnić wybór metody
    5. wyjaśnić, jak powstają poznane fraktale, i napisać rekurencyjną funkcję tworzącą fraktal danego stopnia

## Jak wygląda ten sprawdzian

| | |
| --- | --- |
| **Kiedy** | jedna godzina lekcyjna; termin podany w dzienniku co najmniej tydzień wcześniej |
| **Forma** | programujesz w Pythonie w **pliku startowym**, a odpowiedzi i kod wpisujesz w arkuszu na stronie [sprawdzianów](https://josimate.github.io/sprawdziany/) |
| **Ile zadań** | pięć: reprezentacja liczb, błędy w obliczeniach, wartość wielomianu, metody przybliżone, fraktale — w każdym kilka poleceń oznaczonych poziomem wymagań |
| **Jak liczy się ocena** | **poziomami, nie punktami** — patrz niżej |
| **Co oddajesz** | dokument Word `nr<numer w dzienniku>-dzial3` (nazwa ustawia się sama) przez **Zadania domowe w dzienniku VULCAN**, do końca lekcji |
| **Czego potrzebujesz** | Thonny albo IDLE, plik startowy `dzial3.py` swojej grupy, kartka do obliczeń |

### Plik startowy

Na początku pracy dostaniesz plik `dzial3.py`. Ma **puste funkcje do
uzupełnienia** — każda należy do jednego polecenia arkusza — i kilka
gotowych. Nazwy są takie same jak w szkieletach z lekcji, więc najlepszą
powtórką jest rozwiązanie tamtych szkieletów jeszcze raz, bez zaglądania
do podpowiedzi.

Plik zbudowany tak samo, tylko z innymi danymi, możesz pobrać już teraz:
[**dzial3-start.py**](../pliki/dzial3-start.py). To jest twoja próba
generalna — wyniki, które powinien wypisać, są w ostatnim zadaniu
powtórkowym.

| Uzupełniasz | Gotowe w pliku | Przećwicz w szkielecie |
| --- | --- | --- |
| `rozwiniecie`, `pojedyncza`, `suma_cen` | — | [reprezentacja](../pliki/reprezentacja-szkielet.py) |
| `bledy`, `pierwiastki_stabilne`, `wariancja_stabilna` | `pierwiastki_klasyczne`, `wariancja_skrocona` | [błędy](../pliki/bledy-w-obliczeniach-szkielet.py) |
| `wartosc_naiwnie`, `horner`, `na_dziesietny`, `potega` | stała `CYFRY` | [wielomian](../pliki/wartosc-wielomianu-szkielet.py) |
| `bisekcja`, `pierwiastek_bisekcja`, `pierwiastek_newton` | — | [metody przybliżone](../pliki/metody-przyblizone-szkielet.py) |
| `cantor`, `boki_kocha`, `dywan`, `ifs_krok` | lista `WIERZCHOLKI` | [fraktale](../pliki/fraktale-szkielet.py) |

Uruchamiasz plik klawiszem ++f5++. Blok na dole wypisuje wszystkie wyniki,
o które pyta arkusz, np. `3b) 1A7 (16) = …`. Funkcja jeszcze
nieuzupełniona wypisze `None` — to nie błąd, tylko znak, że czeka na ciebie.
Jedna funkcja z błędem nie zatrzymuje pozostałych.

!!! warning "Jedna różnica względem szkieletów z lekcji"

    Szkielety z lekcji miały na dole **testy**, które mówiły, co przechodzi.
    Plik startowy testów nie ma — tylko **wypisuje** wyniki. Czy są dobre,
    oceniasz sam: policz na kartce mały przykład (tabelka Hornera, dwa kroki
    bisekcji, dywan stopnia 1) i porównaj z tym, co wypisał program.

    Fraktale w pliku są **tekstowe** (napisy z `#`), bez żółwia — działają tak
    samo w Thonnym, w IDLE i w konsoli na tej stronie.

!!! warning "Co wolno, a czego nie"

    **Wolno:** Thonny albo IDLE, wbudowana pomoc Pythona (`help(math)`,
    `help(Decimal)`), kalkulator i kartka. Umiejętność dopytania interpretera
    o składnię jest częścią zawodu, nie ściąganiem.

    **Nie wolno:** otwierać tego serwisu ani innych materiałów z lekcji,
    korzystać z notatek, internetu, czatów, asystentów AI i komunikatorów.

    Telefon zostaje w plecaku. Praca ma pokazać, co umiesz **ty**.

!!! tip "Poprawa"

    To jest praca obejmująca cały dział, więc ocenę z niej **można poprawić**:
    jeden raz, dobrowolnie, w ciągu dwóch tygodni od otrzymania ocenionej
    pracy, w terminie uzgodnionym ze mną. Poprawa obejmuje ten sam zakres
    i ma porównywalną trudność. W dzienniku zostają obie oceny, ale liczy się
    **wyższa** — przystąpienie do poprawy nigdy nie zaszkodzi.

    Zasady w całości: [wymagania edukacyjne i bhp](wymagania-i-bhp.md).

## Jak liczy się ocena

Ta praca **nie jest punktowana**. Nie ma progów procentowych i nie ma sytuacji,
w której brakuje ci jednego punktu do czwórki. Zamiast tego każde polecenie jest
oznaczone literą — poziomem wymagań, tym samym, który widzisz na
[stronie wymagań edukacyjnych](wymagania-i-bhp.md).

| Poziom | Wymagania | Daje ocenę |
| :---: | --- | :---: |
| **K** | konieczne | 2 |
| **P** | podstawowe | 3 |
| **R** | rozszerzające | 4 |
| **D** | dopełniające | 5 |

Ocenę wyznacza **najwyższy poziom, który zaliczysz w całości — razem ze
wszystkimi niższymi**. Nie da się dostać czwórki, przeskakując poziom
podstawowy.

!!! tip "Reguła jednego pudła"

    Poziom jest zaliczony, gdy wykonasz **wszystkie jego polecenia z wyjątkiem
    najwyżej jednego**. Ta tolerancja istnieje po to, żeby jedna pomyłka albo
    jedno przeoczone polecenie nie przekreślało całego poziomu.

    Nie obejmuje ona poleceń oznaczonych gwiazdką **★** — to są umiejętności,
    bez których poziomu po prostu nie ma.

!!! warning "Co z tego wynika dla twojej strategii"

    Opłaca się iść **od dołu**. Domknij najpierw wszystkie polecenia z literą K,
    potem P, i dopiero wtedy sięgaj wyżej. Działający Newton przy
    niedziałającym schemacie Hornera nie da ci czwórki — bo oceny nie sumuje
    się z kawałków.

    Kod oceniam po tym, czy realizuje algorytm z polecenia. Wynik przepisz
    z tego, co **wypisał twój program** — liczba zgodna z kluczem przy kodzie,
    który jej nie daje, nie zalicza polecenia. Dotyczy to zwłaszcza
    zakazów z poleceń: `int(napis, podstawa)` zamiast Hornera albo `**`
    w szybkim potęgowaniu nie zalicza polecenia, nawet gdy wynik się zgadza.

    Szóstki na tej pracy nie ma. Ocenę celującą zdobywa się osobno, **zadaniem
    działowym** ze [spisu tematów](index.md#zadania-na-ocene-celujaca).

    Ocenioną pracę dostaniesz razem z **kartą oceny**: zobaczysz w niej nie
    liczbę, tylko które konkretnie umiejętności masz zaliczone, a które trzeba
    domknąć. To jest też lista, od której zaczynasz, jeżeli idziesz na poprawę.

## Zakres — co musisz umieć na daną ocenę

Każdy wiersz to jedno polecenie na sprawdzianie. **★** oznacza umiejętność,
bez której poziomu nie da się zaliczyć — tolerancja jednego pudła jej nie
obejmuje.

=== "K — na ocenę 2"

    | Musisz umieć | Powtórz w temacie |
    | --- | --- |
    | wyjaśnić, które ułamki mają skończone rozwinięcie dwójkowe, a które okresowe | [Reprezentacja liczb](reprezentacja-liczb.md) |
    | wyjaśnić pojęcia: zapis stało- i zmiennoprzecinkowy, cecha, mantysa, postać znormalizowana, pojedyncza i podwójna precyzja, kod z nadmiarem | [Reprezentacja liczb](reprezentacja-liczb.md) |
    | **★** obliczyć błąd bezwzględny i względny przybliżenia | [Błędy w obliczeniach](bledy-w-obliczeniach.md) |
    | nazwać rodzaj błędu w opisanej sytuacji (reprezentacji, zaokrąglenia, przybliżenia, obcięcia) i wskazać różnicę między algorytmem stabilnym a niestabilnym | [Błędy w obliczeniach](bledy-w-obliczeniach.md) |
    | **★** wyjaśnić schemat Hornera i obliczyć nim wartość wielomianu w tabelce | [Obliczanie wartości wielomianu](wartosc-wielomianu.md) |
    | wyjaśnić, na czym polega metoda przybliżona: dokładność, warunek stopu | [Metody obliczeń przybliżonych](metody-przyblizone.md) |
    | **★** wyjaśnić, czym jest fraktal, podać przykład z przyrody i opisać, jak powstają zbiór Cantora, drzewo binarne, płatek Kocha i dywan Sierpińskiego | [Fraktale](fraktale.md) |

=== "P — na ocenę 3"

    | Musisz umieć | Powtórz w temacie |
    | --- | --- |
    | znaleźć rozwinięcie dwójkowe ułamka: przedokres i okres (`rozwiniecie`) | [Reprezentacja liczb](reprezentacja-liczb.md) |
    | zapisać liczbę w postaci znormalizowanej i wykonać działanie na liczbach zmiennoprzecinkowych | [Reprezentacja liczb](reprezentacja-liczb.md) |
    | **★** znaleźć pierwiastki równania kwadratowego algorytmem niestabilnym i stabilnym | [Błędy w obliczeniach](bledy-w-obliczeniach.md) |
    | **★** napisać `wartosc_naiwnie` i `horner` | [Obliczanie wartości wielomianu](wartosc-wielomianu.md) |
    | wykonać bisekcję na kartce (tabela: a, b, środek, znak) i napisać `bisekcja` | [Metody obliczeń przybliżonych](metody-przyblizone.md) |
    | obliczyć √a bisekcją i metodą Newtona, porównać liczbę kroków | [Metody obliczeń przybliżonych](metody-przyblizone.md) |
    | policzyć elementy fraktala danego stopnia: odcinki Cantora, boki Kocha, kwadraty dywanu | [Fraktale](fraktale.md) |

=== "R — na ocenę 4"

    | Musisz umieć | Powtórz w temacie |
    | --- | --- |
    | zapisać liczbę w pojedynczej precyzji (`pojedyncza`) | [Reprezentacja liczb](reprezentacja-liczb.md) |
    | użyć `Decimal` albo `Fraction` tam, gdzie zaokrąglenia mają znaczenie (`suma_cen`) | [Reprezentacja liczb](reprezentacja-liczb.md) |
    | poprawić program niestabilny: wariancja dwuprzebiegowo, wzór bez odejmowania bliskich liczb | [Błędy w obliczeniach](bledy-w-obliczeniach.md) |
    | **★** użyć schematu Hornera do zamiany z systemu o podstawie p i do szybkiego potęgowania | [Obliczanie wartości wielomianu](wartosc-wielomianu.md) |
    | napisać `pierwiastek_bisekcja` i `pierwiastek_newton` | [Metody obliczeń przybliżonych](metody-przyblizone.md) |
    | **★** napisać rekurencyjną funkcję tworzącą fraktal danego stopnia (`cantor`, `dywan`, `boki_kocha`) | [Fraktale](fraktale.md) |
    | zastosować poznany algorytm w zmienionych warunkach (np. ∛a Newtonem, inna funkcja w bisekcji, inny fraktal) | wszystkie tematy działu |

=== "D — na ocenę 5"

    | Musisz umieć | Powtórz w temacie |
    | --- | --- |
    | **★** wyjaśnić, jak typ (`float`, `Decimal`, `Fraction`) wpłynął na wynik obliczeń | [Błędy w obliczeniach](bledy-w-obliczeniach.md) |
    | opisać przekształcenia IFS trójkąta Sierpińskiego i zapisać jeden krok gry w chaos — w Pythonie (`ifs_krok`) albo formułą arkusza | [Fraktale](fraktale.md) |
    | **★** dobrać metodę do problemu (bisekcja, Newton, Horner, `Decimal`) i uzasadnić wybór | [Metody obliczeń przybliżonych](metody-przyblizone.md) |

Pełna lista wymagań na każdą ocenę jest na stronie
[wymagań edukacyjnych](wymagania-i-bhp.md) — rozwiń „Dział III”.

## Powtórka w pigułce

### 1. Reprezentacja liczb rzeczywistych

**Ułamek na dwójkowy — mnożenie przez 2:** mnożysz część ułamkową przez 2;
część całkowita wyniku (0 albo 1) to kolejna cyfra. Gdy część ułamkowa spadnie
do zera, rozwinięcie jest **skończone**; gdy powtórzy się wcześniejsza — od
tamtego miejsca zaczyna się **okres**.

```text
1/5:  0,2 → 0,4 → 0,8 → 1,6 → 1,2 → 0,4 …   cyfry 0 0 1 1, potem znów 0,4
      1/5 = 0,(0011)₂
```

Ułamek nieskracalny ma **skończone** rozwinięcie dwójkowe dokładnie wtedy, gdy
jego mianownik jest **potęgą dwójki**: 3/8 tak, 1/10 nie. Dlatego `0.1` w
komputerze jest zawsze przybliżeniem.

**Postać znormalizowana:** liczba = mantysa · 2^cecha, mantysa w przedziale
[1, 2), czyli `1,xxx`. Przykład: 101,1₂ = 1,011₂ · 2².

| Format (IEEE 754) | Znak | Cecha | Mantysa | Kod z nadmiarem |
| --- | :---: | :---: | :---: | :---: |
| pojedyncza precyzja (32 bity) | 1 | 8 | 23 | 127 |
| podwójna precyzja (64 bity, `float` w Pythonie) | 1 | 11 | 52 | 1023 |

Wiodącej jedynki mantysy **nie zapisuje się** — jest zawsze. Cechę zapisujesz
w kodzie z nadmiarem: do prawdziwej cechy dodajesz 127 (albo 1023).

```text
5,5 = 101,1₂ = 1,011₂ · 2²   →   znak 0 · cecha 2 + 127 = 129 = 10000001
                                 mantysa 011 i dwadzieścia zer
0 10000001 01100000000000000000000
```

**Stałoprzecinkowo** — przecinek w ustalonym miejscu, stała liczba cyfr po
przecinku (np. grosze jako liczba całkowita). **Zmiennoprzecinkowo** — przecinek
„pływa” razem z cechą: ogromny zakres, ale stała liczba cyfr znaczących.

Gdy liczy się każdy grosz, `float` nie wystarczy: `0.1 + 0.2` daje
`0.30000000000000004`. `Decimal("0.1")` (z **napisu**!) liczy dziesiętnie,
`Fraction(1, 3)` — dokładnie na ułamkach zwykłych.

!!! example "Przewiduj"

    Zapisz 0,375 w pojedynczej precyzji.

    ??? success "Przewiduj, potem sprawdź wynik"

        0,375 = 0,011₂ = 1,1₂ · 2⁻². Cecha −2 + 127 = 125 = `01111101`,
        mantysa `1` i 22 zera:
        `0 01111101 10000000000000000000000`.

### 2. Błędy w obliczeniach

| Błąd | Wzór | Przykład: √2 ≈ 1,41 |
| --- | --- | --- |
| bezwzględny | \|dokładna − przybliżona\| | ≈ 0,00421 |
| względny | bezwzględny / \|dokładna\| | ≈ 0,00298, czyli ok. 0,3% |

Błąd względny dzielisz przez wartość **dokładną**, nie przybliżoną.

| Rodzaj błędu | Skąd się bierze | Przykład |
| --- | --- | --- |
| reprezentacji | liczby nie da się zapisać skończoną liczbą bitów | `0.1` w `float` |
| zaokrąglenia | wynik działania obcina się do dostępnej liczby cyfr | 1/3 zł zapisane jako 0,33 zł |
| obcięcia | z nieskończonego ciągu działań wykonujesz tylko część | e z 10 pierwszych wyrazów szeregu |
| przybliżenia | metoda z założenia daje wynik z dokładnością ε | bisekcja zatrzymana, gdy b − a ≤ ε |

**Utrata cyfr znaczących:** odejmowanie dwóch bardzo bliskich liczb zostawia
same „śmieciowe” cyfry. `(1e16 + 1) - 1e16` daje `0.0`.

**Algorytm stabilny** nie wzmacnia błędów zaokrągleń, **niestabilny** —
wzmacnia. Dwa przykłady z lekcji:

| Problem | Niestabilnie | Stabilnie |
| --- | --- | --- |
| x² + bx + c, duże \|b\| | (−b ± √Δ) / 2a — przy jednym znaku odejmujesz bliskie liczby | q = −(b + znak(b)·√Δ) / 2, pierwiastki q / a i c / q (wzory Viète’a) |
| wariancja | średnia kwadratów − kwadrat średniej | dwa przebiegi: średnia, potem średnia z (x − średnia)² |

```python
d = math.sqrt(b * b - 4 * a * c)
q = -(b + d) / 2 if b >= 0 else -(b - d) / 2   # b i d się DODAJĄ
x1, x2 = q / a, c / q
```

### 3. Schemat Hornera

Wielomian zapisujesz **w postaci zagnieżdżonej** — mnożysz tylko przez x:

```text
2x⁴ − 3x³ + 5x − 7  =  (((2·x − 3)·x + 0)·x + 5)·x − 7
```

Brakującą potęgę (tu x²) zastępuje współczynnik **0** — bez niego wynik będzie
zły. Tabelka dla x = 2:

| współczynnik | 2 | −3 | 0 | 5 | −7 |
| --- | :---: | :---: | :---: | :---: | :---: |
| wynik · 2 + współczynnik | 2 | 1 | 2 | 9 | **11** |

```python
def horner(wsp, x):
    wynik = wsp[0]
    for a in wsp[1:]:
        wynik = wynik * x + a
    return wynik
```

| Stopień n | Algorytm naiwny | Schemat Hornera |
| --- | :---: | :---: |
| liczba mnożeń | n + (n − 1) + … + 1 = n(n + 1)/2 | n |

**Zastosowania:**

- **zamiana z systemu o podstawie p** — cyfry to współczynniki, x to podstawa:
  `2F₁₆ = 2·16 + 15 = 47`;
- **szybkie potęgowanie** — bity wykładnika jak współczynniki: zaczynasz od a,
  dla każdego kolejnego bitu podnosisz do kwadratu, a przy bicie 1 mnożysz
  jeszcze przez a. 3¹³: 13 = 1101₂, więc 3 kwadraty + 2 mnożenia = **5** mnożeń
  zamiast 12;
- **dzielenie przez (x − c)** — kolejne wartości z tabelki to współczynniki
  ilorazu, ostatnia to reszta. Reszta 0 znaczy, że c jest pierwiastkiem.

### 4. Bisekcja i metoda Newtona

Metoda przybliżona daje wynik z zadaną **dokładnością ε** i ma **warunek
stopu** — bez niego pętla nie miałaby końca.

**Bisekcja (połowienie):** jeżeli funkcja ciągła ma na końcach przedziału
[a, b] **różne znaki**, to ma w nim miejsce zerowe. Liczysz środek s, zostawiasz
tę połowę, na której końcach znaki są różne, i powtarzasz, dopóki b − a > ε.

```python
while b - a > eps:
    s = (a + b) / 2
    if f(a) * f(s) <= 0:     # zmiana znaku w lewej połowie
        b = s
    else:
        a = s
return (a + b) / 2
```

Każdy krok **połowi** przedział, więc kroków jest ok. log₂((b − a) / ε):
dla [0, 4] i ε = 0,01 — **9** (4 / 2⁹ ≈ 0,0078 ≤ 0,01). To ta sama idea
co wyszukiwanie binarne w posortowanej liście.

**√a bisekcją:** zero funkcji x² − a w przedziale [0, max(1, a)] — dla a < 1
pierwiastek jest **większy** od a, więc górnym końcem nie może być a.

**Metoda Newtona–Raphsona (stycznych):** z punktu x prowadzisz styczną do
wykresu i bierzesz jej miejsce zerowe:

```text
y = x − f(x) / f′(x)        dla √a (f(x) = x² − a):   y = (x + a / x) / 2   — wzór Herona
                            dla ∛a (f(x) = x³ − a):   y = (2x + a / x²) / 3
```

| | Bisekcja | Newton |
| --- | --- | --- |
| Czego potrzebuje | przedziału ze zmianą znaku | wzoru na pochodną i dobrego punktu startowego |
| Szybkość | jeden bit dokładności na krok — √10, ε = 10⁻⁹: 34 kroki | liczba dobrych cyfr mniej więcej podwaja się w każdym kroku — √10: 7 kroków |
| Kiedy zawodzi | nigdy, gdy jest zmiana znaku | f′(x) = 0 albo start za daleko — przybliżenia się oddalają lub krążą |

**Dobór metody:** brak pochodnej albo potrzebna pewność, że wynik się znajdzie
→ bisekcja; znana pochodna, dobry start, liczy się szybkość → Newton; często
oba razem: kilka kroków bisekcji, żeby dojść blisko, potem Newton.

!!! example "Przewiduj"

    Metoda Newtona dla √3, start x = 3. Jakie są trzy pierwsze przybliżenia?

    ??? success "Przewiduj, potem sprawdź wynik"

        (3 + 3/3)/2 = **2**, (2 + 3/2)/2 = **1,75**, (1,75 + 3/1,75)/2 =
        97/56 ≈ **1,7321** — a √3 ≈ 1,7320508. Po trzech krokach zgadzają się
        już cztery cyfry.

### 5. Fraktale i rekurencja

**Fraktal** to figura **samopodobna**: jej części wyglądają jak pomniejszona
całość. **Stopień** fraktala to liczba powtórzeń konstrukcji — w programie
głębokość rekurencji. W przyrodzie: kalafior romanesco, paproć, linia brzegowa,
naczynia krwionośne i oskrzela, błyskawica.

| Fraktal | Jak powstaje kolejny stopień | Ile elementów w stopniu n |
| --- | --- | --- |
| zbiór Cantora | z każdego odcinka usuwasz środkową trzecią część | 2ⁿ odcinków |
| drzewo binarne | na końcu pnia dwie gałęzie o połowę krótsze, rozchylone o kąt | 2ⁿ − 1 odcinków |
| płatek Kocha | środkową trzecią część każdego boku zastępujesz „daszkiem” z dwóch boków | 3 · 4ⁿ boków, obwód rośnie jak (4/3)ⁿ |
| dywan Sierpińskiego | kwadrat dzielisz na 3 × 3 i usuwasz środkowy | 8ⁿ kwadratów |

**Rekurencja** to funkcja, która woła samą siebie dla mniejszego problemu.
Musi mieć **warunek końca** (stopień 0), inaczej Python przerwie ją błędem
`RecursionError`.

```python
def boki_kocha(n):
    if n == 0:                       # warunek końca — trójkąt
        return 3
    return 4 * boki_kocha(n - 1)     # każdy bok → 4 boki
```

**IFS i gra w chaos:** trzy wierzchołki trójkąta; zaczynasz od dowolnego
punktu, losujesz wierzchołek i przechodzisz do **środka odcinka** między
punktem a tym wierzchołkiem. Po tysiącach kroków punkty układają się w trójkąt
Sierpińskiego. W arkuszu: `=LOS.ZAKR(1;3)` losuje wierzchołek, a współrzędne
następnego punktu liczą zagnieżdżone `JEŻELI` — szczegóły w temacie
[Fraktale](fraktale.md).

### Najczęstsze błędy

| Objaw | Przyczyna | Co zrobić |
| --- | --- | --- |
| `horner` daje zły wynik dla x² + 1 | brakujące potęgi pominięte: `[1, 1]` zamiast `[1, 0, 1]` | każda potęga od najwyższej ma swój współczynnik, brakująca — **0** |
| `na_dziesietny("1A", 16)` kończy się `ValueError` | `int("A")` — litera nie jest cyfrą dziesiętną | wartość cyfry to `CYFRY.index(znak)` |
| bisekcja nigdy się nie kończy | ε mniejsze niż precyzja `float` (np. `1e-20`) albo warunek pętli odwrotny | ε nie mniejsze niż ok. `1e-12`; pętla `while b - a > eps` |
| bisekcja zwraca zły koniec przedziału | po zmianie znaku przesuwasz zły koniec | sprawdzaj znak na **lewej** połowie: `f(a) * f(s) <= 0` → `b = s` |
| √0,25 bisekcją daje 0,25 | przedział [0, a] — dla a < 1 pierwiastek leży poza nim | przedział [0, max(1, a)] |
| `ZeroDivisionError` w metodzie Newtona | f′(x) = 0 w bieżącym punkcie (np. start x = 0 dla √a) | inny punkt startowy; w ogólnej wersji sprawdź `df(x) == 0` i zwróć `None` |
| `RecursionError: maximum recursion depth exceeded` | brak warunku końca albo wywołanie z tym samym `n` | `if n == 0: return …`; wywołuj z `n - 1` |
| `Decimal(0.1)` daje `0.1000000000000000055511…` | `Decimal` utworzony z liczby `float`, która już jest przybliżeniem | twórz z **napisu**: `Decimal("0.1")` |
| błąd względny wychodzi za duży albo `ZeroDivisionError` | dzielisz przez przybliżenie albo wartość dokładna to 0 | dziel przez \|dokładną\|; dla 0 błędu względnego nie ma |

---

## Zadania powtórkowe

Rozwiąż **zanim** rozwiniesz odpowiedź. Sprawdzanie od razu po przeczytaniu
pytania daje złudzenie, że się umie.

??? question "1. Zamień na system dwójkowy 5/8 i 1/5. Które rozwinięcie jest skończone i dlaczego można to przewidzieć bez liczenia?"

    5/8 = **0,101₂** — skończone. 1/5 = **0,(0011)₂** — okresowe.

    Bez liczenia: 8 = 2³ jest potęgą dwójki, a 5 nie jest — ułamek
    nieskracalny ma skończone rozwinięcie dwójkowe tylko wtedy, gdy jego
    mianownik jest potęgą dwójki.

??? question "2. Zapisz liczbę 5,5 w postaci znormalizowanej i w pojedynczej precyzji. Ile wynosi cecha zapisana w kodzie z nadmiarem?"

    5,5 = 101,1₂ = **1,011₂ · 2²**. Cecha 2 + 127 = **129** = `10000001`.

    `0 10000001 01100000000000000000000` — znak 0 (liczba dodatnia), mantysa
    bez wiodącej jedynki: `011` i zera do 23 bitów.

??? question "3. Przybliżasz √2 liczbą 1,41. Oblicz błąd bezwzględny i względny. Jakiego rodzaju są błędy w sytuacjach: a) `0.1 + 0.2 == 0.3` daje `False`, b) e liczone z 10 wyrazów szeregu, c) bisekcja zatrzymana przy b − a ≤ 0,001?"

    √2 = 1,41421356…, więc błąd bezwzględny ≈ **0,00421**, a względny
    ≈ 0,00421 / 1,41421 ≈ **0,00298** (ok. 0,3%).

    a) błąd **reprezentacji** — 0,1 i 0,2 nie mają skończonego zapisu
    dwójkowego; b) błąd **obcięcia** — odrzucasz nieskończony ogon szeregu;
    c) błąd **przybliżenia** — metoda z założenia daje wynik z dokładnością ε.

??? question "4. Dlaczego wzór klasyczny daje zły mniejszy pierwiastek równania x² − 10⁸x + 1 = 0? Co zmienia wersja stabilna?"

    Δ = 10¹⁶ − 4, więc √Δ jest prawie równe 10⁸. Mniejszy pierwiastek to
    (10⁸ − √Δ) / 2 — odejmujesz dwie prawie równe liczby i zostają same
    błędy zaokrągleń. Program z pliku startowego wypisuje dla niego
    `0.745058` zamiast `1.0` (wynik pomnożony przez 10⁸).

    Wersja stabilna liczy najpierw **większy** pierwiastek, w którym b i √Δ
    się dodają, a mniejszy z wzoru Viète’a: x₁ = c / q. Nic nie odejmuje,
    więc nie traci cyfr.

??? question "5. Oblicz schematem Hornera wartość 2x⁴ − 3x³ + 5x − 7 dla x = 2. Ile mnożeń wykona algorytm naiwny, a ile Horner?"

    Współczynniki: `[2, -3, 0, 5, -7]` — zero za brakujące x².

    | 2 | −3 | 0 | 5 | −7 |
    | :---: | :---: | :---: | :---: | :---: |
    | 2 | 1 | 2 | 9 | **11** |

    Wartość: **11**. Mnożeń: naiwnie 4 + 3 + 2 + 1 = **10**, Hornerem **4**.

??? question "6. Zmienione warunki. a) Podziel x³ − 4x² + x + 6 przez (x − 2) schematem Hornera — czy 2 jest pierwiastkiem? b) Ile mnożeń wykona szybkie potęgowanie dla 3¹³?"

    a) Tabelka dla c = 2: 1, −2, −3, **0**. Iloraz **x² − 2x − 3**, reszta
    **0** — więc 2 jest pierwiastkiem.

    b) 13 = 1101₂. Po pierwszej jedynce zostają bity 1, 0, 1: trzy kwadraty
    i dwa dodatkowe mnożenia przez 3 — razem **5** mnożeń (naiwnie 12).

??? question "7. Wykonaj na kartce trzy kroki bisekcji dla f(x) = x² − 3 na [1, 2]. Ile kroków potrzeba na przedziale [0, 4] przy ε = 0,01?"

    | krok | a | b | s | f(s) |
    | :---: | :---: | :---: | :---: | :---: |
    | 1 | 1 | 2 | 1,5 | −0,75 |
    | 2 | 1,5 | 2 | 1,75 | +0,0625 |
    | 3 | 1,5 | 1,75 | 1,625 | −0,359375 |

    Po trzech krokach przedział to [1,625; 1,75], środek **1,6875**
    (√3 ≈ 1,732).

    Na [0, 4]: szukasz najmniejszego k, dla którego 4 / 2ᵏ ≤ 0,01, czyli
    2ᵏ ≥ 400 — **k = 9**.

??? question "8. Zmienione warunki: jak przerobić `pierwiastek_newton` na pierwiastek sześcienny? Policz trzy kroki dla ∛8 ze startu x = 8."

    f(x) = x³ − a, f′(x) = 3x², więc krok Newtona to
    **y = (2x + a / x²) / 3**. Warunek stopu i liczenie kroków — bez zmian.

    Dla a = 8: 8 → **5,375** → **3,6756** → **2,6478** → … → 2. Start daleko
    od wyniku, więc pierwsze kroki są wolne; potem liczba dobrych cyfr szybko
    rośnie.

    W bisekcji zmiana jest jeszcze mniejsza: zamiast `s * s < a` piszesz
    `s * s * s < a`.

??? question "9. Dobierz metodę i uzasadnij: a) miejsce zerowe funkcji, o której wiesz tylko, że f(0) < 0 i f(5) > 0; b) √ liczona milion razy w grze; c) suma wpłat na koncie klasowym."

    a) **Bisekcja** — wymaga tylko ciągłości i zmiany znaku; zawsze się
    zatrzyma. Newton potrzebuje pochodnej i dobrego startu.

    b) **Newton (Heron)** — kilka kroków zamiast kilkudziesięciu; start można
    wziąć z poprzedniej klatki, więc jest blisko wyniku.

    c) **`Decimal`** — kwoty dziesiętne nie mają skończonego zapisu
    dwójkowego, a w pieniądzach liczy się każdy grosz. To nie jest wybór
    metody przybliżonej, tylko typu — też trzeba go uzasadnić.

??? question "10. Fraktale: ile odcinków ma ostatni wiersz zbioru Cantora stopnia 3, ile znaków `#` ma dywan Sierpińskiego stopnia 2, ile boków i jaki obwód ma płatek Kocha stopnia 2 z trójkąta o boku 1?"

    Cantor: 2³ = **8** odcinków. Dywan: 8² = **64** znaki `#` (w kwadracie
    9 × 9). Płatek Kocha: 3 · 4² = **48** boków po 1/9, obwód
    48/9 = 16/3 ≈ **5,33**.

??? question "11. Gra w chaos (trójkąt (0, 0), (1, 0), (0,5; 1)): start w (0, 0), wylosowano kolejno wierzchołki nr 1 i nr 2 (licząc od 0). Gdzie są dwa kolejne punkty?"

    Środek (0, 0) i (1, 0): **(0,5; 0)**. Środek (0,5; 0) i (0,5; 1):
    **(0,5; 0,5)**.

    W Pythonie to dwa wywołania `ifs_krok`; w arkuszu — dwa wiersze, każdy
    liczony z poprzedniego.

??? question "12. Próba z plikiem startowym: rozwiąż `dzial3-start.py` i porównaj wynik."

    Uzupełnij funkcje bez zaglądania do szkieletów, uruchom ++f5++ i dopiero
    wtedy rozwiń wynik poniżej.

    ??? success "Co powinien wypisać plik"

        ```text
        1b) rozwinięcie 3/10: ('0', '1001')
        1b) rozwinięcie 5/12: ('01', '10')
        1c) pojedyncza(-10.25): 1 10000010 01001000000000000000000
        1d) float:   0.6000000000000001
        1d) Decimal: 0.60
        2a) błędy π ≈ 3.14: (0.001593, 0.000507)
        2b) klasycznie · 10⁸: 0.745058
        2b) stabilnie  · 10⁸: 1.0
        2c) wariancja skrócona: 0.0
        2c) wariancja stabilna: 1.25
        3a) naiwnie   3x³ − 2x + 5 dla x = 2: 25
        3a) Hornerem  3x³ − 2x + 5 dla x = 2: 25
        3b) 1A7 (16) = 423
        3b) 2101 (3) = 64
        3c) 2²⁰ i liczba mnożeń: (1048576, 5)
        4a) zero x³ − 2x − 5 w [2, 3]: 2.09455
        4b) √10 bisekcją: (3.162278, 34)
        4c) √10 Newtonem: (3.162278, 7)
        5a) Cantor stopnia 2: ['#########', '###   ###', '# #   # #']
        5b) boki płatka Kocha stopnia 4: 768
        5c) znaków # w dywanie stopnia 3: 512
        5d) ifs_krok((0.2, 0.6), 2): (0.35, 0.8)
        ```

        Wiersze `2b) klasycznie` i `2c) wariancja skrócona` liczą gotowe,
        **niestabilne** funkcje — ich złe wyniki są celowe. Porównaj je
        z wersjami stabilnymi i powiedz, skąd różnica.

---

## Sprawdź się

<div class="quiz" markdown="0">
<script type="application/json">
[
  {
    "pytanie": "Który ułamek ma skończone rozwinięcie dwójkowe?",
    "opcje": ["1/10", "3/8", "1/3", "2/5"],
    "poprawna": 1,
    "wyjasnienie": "Ułamek nieskracalny ma skończone rozwinięcie dwójkowe, gdy mianownik jest potęgą dwójki: 8 = 2³. Mianowniki 10, 3 i 5 mają inne czynniki pierwsze niż 2."
  },
  {
    "pytanie": "Ile bitów ma cecha w pojedynczej precyzji i z jakim nadmiarem się ją zapisuje?",
    "opcje": ["11 bitów, nadmiar 1023", "23 bity, bez nadmiaru", "8 bitów, nadmiar 127", "8 bitów, nadmiar 128"],
    "poprawna": 2,
    "wyjasnienie": "Pojedyncza precyzja: 1 bit znaku, 8 bitów cechy (nadmiar 127), 23 bity mantysy. 11 bitów i nadmiar 1023 to podwójna precyzja."
  },
  {
    "pytanie": "Liczbę 200 przybliżono liczbą 198. Ile wynosi błąd względny?",
    "opcje": ["2", "0,99", "około 0,0101", "0,01"],
    "poprawna": 3,
    "wyjasnienie": "Błąd bezwzględny to 2, a względny 2 / 200 = 0,01. Dzielisz przez wartość dokładną; 2 / 198 ≈ 0,0101 to częsta pomyłka."
  },
  {
    "pytanie": "Liczbę e obliczono jako sumę pierwszych 10 wyrazów szeregu 1/0! + 1/1! + 1/2! + … Jaki to rodzaj błędu?",
    "opcje": ["obcięcia", "reprezentacji", "zaokrąglenia", "nie ma tu błędu"],
    "poprawna": 0,
    "wyjasnienie": "Z nieskończonego szeregu wzięto tylko część — odrzucony ogon to błąd obcięcia."
  },
  {
    "pytanie": "Dlaczego wzór (−b + √Δ) / 2a daje zły wynik dla x² + 10⁸x + 1 = 0?",
    "opcje": ["Bo Δ jest ujemna", "Bo √Δ jest prawie równe b i odejmujesz dwie bardzo bliskie liczby — giną cyfry znaczące", "Bo float nie mieści liczby 10⁸", "Bo math.sqrt liczy pierwiastek niedokładnie"],
    "poprawna": 1,
    "wyjasnienie": "Odejmowanie bliskich liczb zostawia same błędy zaokrągleń. Wersja stabilna liczy najpierw drugi pierwiastek (b i √Δ się dodają), a ten mały ze wzoru Viète’a c / q."
  },
  {
    "pytanie": "Ile mnożeń wykona schemat Hornera dla wielomianu stopnia 8?",
    "opcje": ["9", "36", "8", "16"],
    "poprawna": 2,
    "wyjasnienie": "Jedno mnożenie na każdy współczynnik poza pierwszym, a współczynników jest 9. Algorytm naiwny potrzebuje 8 + 7 + … + 1 = 36."
  },
  {
    "pytanie": "Co zwróci horner([1, 0, 1], 3)?",
    "opcje": ["10", "7", "4", "9"],
    "poprawna": 0,
    "wyjasnienie": "To wielomian x² + 1: (1 · 3 + 0) · 3 + 1 = 10. Wynik 4 wyszedłby z listy [1, 1], w której brakuje zera za x."
  },
  {
    "pytanie": "Bisekcja na przedziale [0, 1] działa, dopóki b − a > 0,001. Ile wykona kroków?",
    "opcje": ["3", "1000", "20", "10"],
    "poprawna": 3,
    "wyjasnienie": "Po k krokach przedział ma długość 1 / 2ᵏ. 2⁹ = 512 to za mało, 2¹⁰ = 1024 ≥ 1000 — więc 10 kroków."
  },
  {
    "pytanie": "Jak wygląda krok metody Newtona dla √a?",
    "opcje": ["y = x − a / 2", "y = (x + a / x) / 2", "y = (x + a) / 2", "y = x · x − a"],
    "poprawna": 1,
    "wyjasnienie": "Dla f(x) = x² − a krok x − f(x) / f′(x) upraszcza się do średniej x i a / x — to wzór Herona."
  },
  {
    "pytanie": "Kiedy metoda Newtona może zawieść, a bisekcja nie?",
    "opcje": ["Gdy f′(x) = 0 w którymś kroku albo punkt startowy jest za daleko od wyniku", "Gdy f(a) i f(b) mają ten sam znak", "Gdy funkcja jest malejąca", "Gdy ε jest mniejsze niż 0,001"],
    "poprawna": 0,
    "wyjasnienie": "Newton dzieli przez pochodną i zależy od startu. Bisekcja przy zmianie znaku zawsze się zatrzyma — przy tym samym znaku na końcach nie zaczyna w ogóle, więc druga odpowiedź dotyczy bisekcji."
  },
  {
    "pytanie": "Ile znaków # ma dywan Sierpińskiego stopnia 2 (kwadrat 9 × 9)?",
    "opcje": ["81", "72", "64", "27"],
    "poprawna": 2,
    "wyjasnienie": "W każdym stopniu zostaje 8 z 9 kwadratów: 8² = 64. 72 wyszłoby, gdyby usunąć tylko jeden środkowy kwadrat 3 × 3."
  },
  {
    "pytanie": "Co jest warunkiem końca w rekurencyjnej funkcji boki_kocha(n)?",
    "opcje": ["n == 1 → zwróć 4", "Nie jest potrzebny — rekurencja sama się zatrzyma", "n < 0 → zwróć 0", "n == 0 → zwróć 3"],
    "poprawna": 3,
    "wyjasnienie": "Płatek stopnia 0 to trójkąt — 3 boki. Bez warunku końca funkcja wołałaby się w nieskończoność, aż Python przerwie ją błędem RecursionError."
  }
]
</script>
</div>

---

## Lista kontrolna przed sprawdzianem

Odhacz dopiero wtedy, gdy potrafisz to **zrobić**, a nie „kojarzysz”. Idź od
góry: dopóki blok K nie jest odhaczony w całości, nie ma sensu zaglądać do D.

**Poziom K — na ocenę 2**

- [ ] wiem, które ułamki mają skończone rozwinięcie dwójkowe
- [ ] wyjaśniam: stało- i zmiennoprzecinkowy, cecha, mantysa, postać znormalizowana, pojedyncza i podwójna precyzja, kod z nadmiarem
- [ ] ★ obliczam błąd bezwzględny i względny
- [ ] nazywam rodzaj błędu w opisanej sytuacji; wiem, czym różni się algorytm stabilny od niestabilnego
- [ ] ★ obliczam wartość wielomianu schematem Hornera w tabelce
- [ ] wyjaśniam, czym są dokładność i warunek stopu w metodzie przybliżonej
- [ ] ★ wyjaśniam, czym jest fraktal, i opisuję, jak powstają Cantor, drzewo, Koch i dywan

**Poziom P — na ocenę 3**

- [ ] znajduję przedokres i okres rozwinięcia dwójkowego ułamka
- [ ] zapisuję liczbę w postaci znormalizowanej i wykonuję działanie na liczbach zmiennoprzecinkowych
- [ ] ★ znajduję pierwiastki równania kwadratowego wzorem klasycznym i stabilnym
- [ ] ★ piszę `wartosc_naiwnie` i `horner`
- [ ] wykonuję bisekcję na kartce i piszę `bisekcja`
- [ ] liczę √a bisekcją i Newtonem i porównuję liczbę kroków
- [ ] liczę elementy fraktala danego stopnia

**Poziom R — na ocenę 4**

- [ ] zapisuję liczbę w pojedynczej precyzji
- [ ] używam `Decimal` z napisu tam, gdzie liczy się każdy grosz
- [ ] poprawiam program niestabilny (wariancja, odejmowanie bliskich liczb)
- [ ] ★ zamieniam liczbę z systemu o podstawie p i potęguję szybko schematem Hornera
- [ ] piszę `pierwiastek_bisekcja` i `pierwiastek_newton`
- [ ] ★ piszę rekurencyjnie fraktal danego stopnia
- [ ] przerabiam poznany algorytm na zmienione warunki (∛a, inna funkcja, inny fraktal)

**Poziom D — na ocenę 5**

- [ ] ★ wyjaśniam, jak typ (`float`, `Decimal`, `Fraction`) wpłynął na wynik
- [ ] opisuję IFS trójkąta Sierpińskiego i zapisuję krok gry w chaos
- [ ] ★ dobieram metodę do problemu i uzasadniam wybór

Jeżeli któryś punkt zostaje nieodhaczony — wracasz do tematu z kolumny po prawej
w tabeli zakresu, a nie do tej strony. Ta jest streszczeniem, nie materiałem.

---

*Zakres odpowiada wymaganiom działu III wypisanym na stronie [wymagań
edukacyjnych](wymagania-i-bhp.md). Wyniki zadań powtórkowych i próby z plikiem
startowym policzono programem 9 grudnia 2026 r. Termin pracy klasowej zostanie
podany z tygodniowym wyprzedzeniem.*

Następny temat: [Wyszukiwanie wzorca w tekście](wyszukiwanie-wzorca.md).
