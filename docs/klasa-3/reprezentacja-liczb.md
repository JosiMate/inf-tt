# Reprezentacja liczb rzeczywistych w komputerze

!!! abstract "O tym temacie"

    **4 godziny lekcyjne** · Dział III. Algorytmy numeryczne · podstawa
    programowa **I.1, I.2a, I.3, RI.2, RI.3, RI.4, RI.5, RI.7, RI.8, RI.9,
    RI.10, II.1, RII.1, RII.2, RI+II.2b**

    Wpisz w Pythonie `0.1 + 0.2` — dostaniesz `0.30000000000000004`. To nie
    jest błąd Pythona, tylko skutek tego, **jak komputer zapisuje ułamki**:
    w systemie dwójkowym, na stałej liczbie bitów. W tym temacie zobaczysz
    ten zapis od środka — od ułamków dwójkowych przez cechę i mantysę aż po
    32 bity liczby pojedynczej precyzji — i nauczysz się z niego korzystać
    świadomie. Cały dział algorytmów numerycznych stoi na tym fundamencie.

    ??? abstract "Plan czterech lekcji"

        | Lekcja | Sekcje | Ćwiczenia |
        | :---: | --- | --- |
        | 1 | 1. Ułamki dwójkowe · 2. Skończone czy okresowe | 1 (na kartce), 2 |
        | 2 | 3. Stało- i zmiennoprzecinkowa · 4. Postać znormalizowana | 1 (punkt 4), 3 |
        | 3 | 5. Standard IEEE 754 | 4 |
        | 4 | 6. Skończona precyzja w Pythonie · Najczęstsze błędy | 5, 6, quiz, karta pracy |

??? rozgrzewka "Na rozgrzewkę — 3 minuty, bez zaglądania"

    Odpowiedz w zeszycie, zanim zaczniesz nowy temat. Odpowiedzi rozwiń
    dopiero wtedy, gdy wszyscy skończą — nie liczą się do oceny.

    1. **Z poprzedniej lekcji.** Dlaczego algorytm Dijkstry może się pomylić, gdy graf ma krawędzie o ujemnych wagach?
    2. **Sprzed kilku tygodni.** Oblicz wyrażenie zapisane w ONP: `5 1 - 2 3 + *`.
    3. **Z dawniejszych tematów.** Zapisz liczbę 13 w systemie dwójkowym, a liczbę `10110₂` — w dziesiętnym.

    ??? success "Odpowiedzi"

        1. Zatwierdzony wierzchołek uznaje się za ostateczny, a krawędź o ujemnej wadze mogłaby później skrócić drogę do niego.
        2. 20 — najpierw 5 − 1 = 4, potem 2 + 3 = 5, na końcu 4 · 5.
        3. 13 = `1101₂` (8 + 4 + 1); `10110₂` = 16 + 4 + 2 = **22**.

!!! success "Kryteria sukcesu — sprawdź się na koniec tematu"

    Po tym temacie:

    1. Zamienię ułamek dziesiętny na dwójkowy i dwójkowy na dziesiętny.
    2. Powiem, który ułamek ma skończone rozwinięcie dwójkowe, a który okresowe — bez liczenia cyfr — i znajdę jego okres.
    3. Wyjaśnię różnicę między zapisem stałoprzecinkowym a zmiennoprzecinkowym.
    4. Zapiszę liczbę w postaci znormalizowanej, nazwę jej cechę i mantysę i wykonam na takich liczbach dodawanie i mnożenie.
    5. Zapiszę liczbę dziesiętną jako liczbę pojedynczej precyzji (32 bity) i odczytam wartość z takiego zapisu; wyjaśnię, czym jest kod z nadmiarem.
    6. Przewidzę, kiedy `float` w Pythonie da wynik niedokładny, i dobiorę `Decimal` albo `Fraction` tam, gdzie dokładność ma znaczenie.

!!! tip "Przykłady uruchomisz na tej stronie"

    Pod przykładami są okienka z Pythonem: zmień kod i kliknij **▶ Uruchom**
    (albo ++ctrl+enter++). **Zanim klikniesz, przewiduj** wynik — sprawdzisz
    go w ramce „Przewiduj, potem sprawdź wynik”. Pod ćwiczeniami są
    podpowiedzi; odsłaniaj je po kolei, dopiero gdy utkniesz.

## 1. Ułamki w systemie dwójkowym

W systemie dziesiętnym cyfry po przecinku to dziesiąte, setne, tysięczne.
W dwójkowym — **połówki, ćwiartki, ósemki**:

| Pozycja | 2² | 2¹ | 2⁰ | , | 2⁻¹ | 2⁻² | 2⁻³ | 2⁻⁴ |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Waga | 4 | 2 | 1 | , | 0,5 | 0,25 | 0,125 | 0,0625 |
| `101,101₂` | 1 | 0 | 1 | , | 1 | 0 | 1 | 0 |

`101,101₂` = 4 + 1 + 0,5 + 0,125 = **5,625**.

**Z dwójkowego na dziesiętny** — sumujesz wagi pozycji, na których stoją
jedynki. **Z dziesiętnego na dwójkowy** część całkowitą zamieniasz jak
zawsze (dzielenie przez 2), a część ułamkową **mnożysz przez 2**: część
całkowita iloczynu to kolejna cyfra, dalej mnożysz samą część ułamkową.

```text
0,625 · 2 = 1,25   → cyfra 1, zostaje 0,25
0,25  · 2 = 0,5    → cyfra 0, zostaje 0,5
0,5   · 2 = 1,0    → cyfra 1, zostaje 0      koniec
0,625 = 0,101₂
```

Liczba z częścią całkowitą: 13,25 = `1101₂` + `0,01₂` = **`1101,01₂`**.

Teraz spróbuj tego samego z 0,1:

```text
0,1 · 2 = 0,2  → 0        0,6 · 2 = 1,2  → 1
0,2 · 2 = 0,4  → 0        0,2 · 2 = 0,4  → 0   ← znowu 0,2!
0,4 · 2 = 0,8  → 0        0,4 · 2 = 0,8  → 0
0,8 · 2 = 1,6  → 1        …
```

Część ułamkowa 0,2 wraca, więc cyfry `0011` będą się powtarzać bez końca:
**0,1 = 0,0(0011)₂**. Program poniżej liczy cyfry na ułamku zwykłym
(licznik i mianownik), a nie na `float` — żeby rachunek był dokładny.

```python
def dwojkowo(licznik, mianownik, cyfr):
    cyfry = ""
    for _ in range(cyfr):
        licznik *= 2
        cyfry += str(licznik // mianownik)
        licznik %= mianownik
    return "0." + cyfry

print(dwojkowo(5, 8, 6))
print(dwojkowo(1, 10, 20))
print(dwojkowo(1, 3, 10))
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    0.101000
    0.00011001100110011001
    0.0101010101
    ```

    5/8 kończy się po trzech cyfrach, 1/10 ma okres `0011`, a 1/3 — okres `01`.

## 2. Skończone czy okresowe

W systemie dziesiętnym 1/4 = 0,25, a 1/3 = 0,(3). Rozstrzyga o tym
**mianownik**: ułamek nieskracalny ma skończone rozwinięcie dziesiętne
tylko wtedy, gdy mianownik nie ma innych dzielników pierwszych niż 2 i 5 —
dzielników podstawy 10.

W systemie dwójkowym podstawa ma tylko jeden dzielnik pierwszy, więc reguła
jest ostrzejsza:

!!! info "Kiedy rozwinięcie dwójkowe jest skończone"

    Ułamek **nieskracalny** `p/q` ma skończone rozwinięcie dwójkowe wtedy
    i tylko wtedy, gdy mianownik `q` jest **potęgą dwójki** (1, 2, 4, 8, 16, …).
    Każdy inny ułamek ma rozwinięcie okresowe.

Dlaczego: liczba z `k` cyframi po przecinku to `m / 2ᵏ`. Jeśli więc
rozwinięcie jest skończone, mianownik da się sprowadzić do potęgi dwójki.
I odwrotnie: przy mnożeniu przez 2 reszta z dzielenia przez `q` może
przyjąć tylko `q − 1` niezerowych wartości, więc jeśli nie spadnie do zera,
musi się kiedyś **powtórzyć** — i od tej chwili powtarzają się też cyfry.

| Ułamek | Po skróceniu | Rozwinięcie dwójkowe |
| --- | --- | --- |
| 3/8 | 3/8, mianownik 2³ | `0,011` — skończone |
| 3/12 | 1/4, mianownik 2² | `0,01` — skończone |
| 1/10 | 1/10, dzielnik 5 | `0,0(0011)` — okresowe |
| 1/5 | 1/5 | `0,(0011)` — okresowe |
| 5/12 | 5/12, dzielnik 3 | `0,01(10)` — okresowe |
| 7/10 | 7/10 | `0,1(0110)` — okresowe |

Wniosek, który przyda się w sekcji 5: **0,1, 0,2 czy 0,7 nie da się zapisać
dwójkowo dokładnie** — na żadnej skończonej liczbie bitów. Każda z tych
liczb w komputerze jest przybliżona.

!!! example "Przewiduj"

    Które z ułamków 7/16, 9/20, 6/8 i 2/6 mają skończone rozwinięcie
    dwójkowe? Odpowiedz bez liczenia cyfr.

    ??? success "Przewiduj, potem sprawdź wynik"

        Skończone: **7/16** (mianownik 2⁴) i **6/8** = 3/4. Okresowe: 9/20
        (dzielnik 5) i 2/6 = 1/3. Pułapka: 6/8 i 2/6 trzeba najpierw skrócić.

## 3. Zapis stałoprzecinkowy i zmiennoprzecinkowy

**Zapis stałoprzecinkowy** dzieli bity na stałe: tyle na część całkowitą,
tyle na ułamkową. W przykładowym bajcie 4 + 4:

```text
0110 1100  =  0110,1100₂  =  6,75
```

| | 4 bity całkowite + 4 ułamkowe |
| --- | --- |
| najmniejsza dodatnia liczba (krok) | `0000,0001₂` = 0,0625 |
| największa liczba | `1111,1111₂` = 15,9375 |
| 0,1 | nie da się — najbliższa jest `0000,0010₂` = 0,125 |

Odstęp między sąsiednimi liczbami jest wszędzie **taki sam** (0,0625).
To wygodne, gdy wszystkie wartości mają podobną wielkość — kwoty
w groszach, odczyty czujnika w tysięcznych stopnia — i dlatego tak liczą
proste mikrokontrolery i systemy finansowe. Kłopot zaczyna się, gdy
w jednym programie potrzebujesz liczb bardzo dużych i bardzo małych:
masa Ziemi (6·10²⁴ kg) i masa elektronu (9,1·10⁻³¹ kg).

**Zapis zmiennoprzecinkowy** robi to, co fizyk w notacji naukowej:
zapisuje **cyfry znaczące** i osobno **wykładnik**, który mówi, gdzie stoi
przecinek. Przecinek „pływa” — stąd nazwa (ang. *floating point*). Za tę
swobodę płaci się nierównym krokiem: liczby zapisane dokładnie leżą gęsto
przy zerze i coraz rzadziej, im dalej od niego.

## 4. Postać znormalizowana — cecha i mantysa

Każdą liczbę różną od zera da się zapisać jako

```text
x = (−1)^z · m · 2^c        gdzie 1 ≤ m < 2
```

- `z` — **znak** (0 dla liczby dodatniej, 1 dla ujemnej),
- `m` — **mantysa**: liczba w postaci `1,xxx₂`,
- `c` — **cecha** (wykładnik): liczba całkowita, mówi, o ile miejsc przesunięto przecinek.

To jest **postać znormalizowana**: przecinek przesuwasz tak, żeby przed
nim stała dokładnie jedna jedynka. Przesunięcie w lewo zwiększa cechę,
w prawo — zmniejsza.

| Liczba | Dwójkowo | Postać znormalizowana |
| --- | --- | --- |
| 6,75 | `110,11` | `1,1011 · 2²` |
| 13,25 | `1101,01` | `1,10101 · 2³` |
| 0,15625 | `0,00101` | `1,01 · 2⁻³` |
| −0,375 | `−0,011` | `−1,1 · 2⁻²` |

Postać znormalizowana jest **jednoznaczna** — dla każdej liczby jest tylko
jedna — i nie marnuje bitów na zera na początku.

### Działania na liczbach zmiennoprzecinkowych

Żeby zobaczyć, gdzie gubią się cyfry, weźmy maleńki format: mantysa ma
**4 cyfry po przecinku**, jak w kalkulatorze z krótkim wyświetlaczem.

**Mnożenie** — mnożysz mantysy, dodajesz cechy, normalizujesz:

```text
  (1,1 · 2¹) · (1,1 · 2⁰)        3 · 1,5
= (1,1 · 1,1) · 2¹⁺⁰
= 10,01 · 2¹                      mantysa ≥ 2 — trzeba znormalizować
= 1,001 · 2²                      = 4,5  ✓
```

**Dodawanie** — najpierw **wyrównujesz cechy** do większej: mantysę
mniejszej liczby przesuwasz w prawo. Bity, które wypadną poza mantysę,
przepadają:

```text
  1,0110 · 2⁴                     22
+ 1,0011 · 2⁰                     1,1875
                                  wyrównanie do cechy 4: 0,00010011 · 2⁴
                                  w mantysie mieszczą się 4 cyfry: 0,0001
= 1,0111 · 2⁴                     = 23, a nie 23,1875
```

Dodawanie liczby bardzo małej do bardzo dużej może jej **w ogóle nie
zauważyć** — to jeden z błędów, którymi zajmiesz się w następnym temacie.

!!! example "Przewiduj"

    W tym samym formacie (4 cyfry mantysy po przecinku) oblicz
    `1,0000 · 2⁵ + 1,1000 · 2⁰`, czyli 32 + 1,5.

    ??? success "Przewiduj, potem sprawdź wynik"

        Wyrównanie do cechy 5: `1,1 · 2⁰` = `0,000011 · 2⁵`. W czterech cyfrach mantysy mieści się `0,0000` —
        cała druga liczba przepada. Wynik: `1,0000 · 2⁵` = **32**.

## 5. Standard IEEE 754 — pojedyncza i podwójna precyzja

Komputery zapisują liczby zmiennoprzecinkowe według standardu **IEEE 754**.
Liczba ma trzy pola bitów:

| Format | Razem | Znak | Cecha | Mantysa | Nadmiar | Cyfr dziesiętnych |
| --- | :---: | :---: | :---: | :---: | :---: | :---: |
| **pojedyncza precyzja** (`float` w C) | 32 | 1 | 8 | 23 | 127 | ok. 7 |
| **podwójna precyzja** (`double` w C, `float` w Pythonie) | 64 | 1 | 11 | 52 | 1023 | ok. 15–16 |

Dwa sprytne pomysły:

- **Ukryta jedynka.** W postaci znormalizowanej przed przecinkiem zawsze
  stoi 1, więc jej się **nie zapisuje**. 23 bity mantysy to tylko cyfry po
  przecinku — razem z ukrytą jedynką liczba ma 24 cyfry znaczące.
- **Kod z nadmiarem.** Cecha bywa ujemna, ale nie zapisuje się jej w U2.
  Do cechy dodaje się stałą — **nadmiar** (ang. *bias*) — i zapisuje wynik
  jako zwykłą liczbę bez znaku. Dla pojedynczej precyzji nadmiar to 127:
  cecha 2 jest zapisana jako 129, cecha −3 jako 124. Dzięki temu dwie
  liczby dodatnie porównuje się tak samo jak liczby całkowite.

### Krok po kroku: −6,75 w pojedynczej precyzji

1. Znak: liczba ujemna → `1`.
2. Dwójkowo: 6,75 = `110,11₂`.
3. Postać znormalizowana: `1,1011 · 2²` — cecha 2.
4. Cecha z nadmiarem: 2 + 127 = 129 = `10000001₂`.
5. Mantysa bez ukrytej jedynki: `1011`, dopełniona zerami do 23 bitów.

```text
znak  cecha      mantysa
 1    10000001   10110000000000000000000      = C0D80000₁₆
```

Odczyt idzie w drugą stronę: `wartość = (−1)^znak · (1 + mantysa / 2²³) · 2^(cecha − 127)`.

### A co z 0,1?

0,1 = `0,0(0011)₂` = `1,1001100110011…₂ · 2⁻⁴`. Cecha −4 + 127 = 123.
Mantysa ma tylko 23 bity, a okres trwa bez końca — więc trzeba ją
**zaokrąglić**. IEEE 754 zaokrągla do najbliższej możliwej wartości:

```text
 0    01111011   10011001100110011001101      = 3DCCCCCD₁₆
                                        ↑ ostatni bit zaokrąglony w górę
```

Zapisana liczba to nie 0,1, tylko **0,100000001490116…** W podwójnej
precyzji przybliżenie jest lepsze, ale też nie dokładne. Python pozwala
podejrzeć bity modułem `struct` (`">f"` — pojedyncza precyzja, `">d"` —
podwójna):

```python
import struct

def bity(x):
    b = format(int(struct.pack(">f", x).hex(), 16), "032b")
    return f"{b[0]} {b[1:9]} {b[9:]}"

print(bity(-6.75))
print(bity(0.1))
print(struct.unpack(">f", struct.pack(">f", 0.1))[0])
print(struct.pack(">d", 0.1).hex())
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    1 10000001 10110000000000000000000
    0 01111011 10011001100110011001101
    0.10000000149011612
    3fb999999999999a
    ```

    Trzeci wiersz to wartość, którą naprawdę przechowuje pojedyncza
    precyzja zamiast 0,1. Czwarty — 64 bity podwójnej precyzji w zapisie
    szesnastkowym: znak 0, cecha `3fb` = 1019 = −4 + 1023.

| | Pojedyncza precyzja | Podwójna precyzja |
| --- | --- | --- |
| największa liczba | ok. 3,4 · 10³⁸ | ok. 1,8 · 10³⁰⁸ |
| najmniejsza dodatnia znormalizowana | ok. 1,2 · 10⁻³⁸ | ok. 2,2 · 10⁻³⁰⁸ |
| liczby całkowite zapisane dokładnie | do 2²⁴ = 16 777 216 | do 2⁵³ = 9 007 199 254 740 992 |

Dwie wartości cechy są zarezerwowane: same zera (zero i liczby bardzo bliskie
zeru) i same jedynki (nieskończoność `inf` i „nie-liczba” `nan`, np. wynik
`0 · inf`).

## 6. Skończona precyzja w Pythonie

`float` w Pythonie to liczba **podwójnej precyzji**. Najważniejsze skutki:

```python
print(0.1 + 0.2)
print(0.1 + 0.2 == 0.3)

suma = 0.0
for _ in range(10):
    suma += 0.1
print(suma)

print(round(2.675, 2))
print(2 ** 53 + 1.0)
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    0.30000000000000004
    False
    0.9999999999999999
    2.67
    9007199254740992.0
    ```

    - Przybliżenia 0,1 i 0,2 sumują się do liczby, której najbliższy
      `float` nie jest tym samym co najbliższy `float` liczby 0,3.
    - Dziesięć razy dodane 0,1 kumuluje błąd i nie daje dokładnie 1.
    - 2,675 jest zapisane jako 2,67499999999999982…, więc zaokrąglenie
      do dwóch miejsc daje 2,67, a nie 2,68.
    - Powyżej 2⁵³ odstęp między sąsiednimi `float` wynosi 2 — liczby
      nieparzystej 2⁵³ + 1 nie da się zapisać.

### Jak z tym żyć

**Nie porównuj liczb `float` przez `==`.** Sprawdzaj, czy są dostatecznie
blisko: `math.isclose(0.1 + 0.2, 0.3)` daje `True`.

**Gdy liczy się każda cyfra — moduł `decimal`.** `Decimal` liczy
w systemie **dziesiętnym**, więc 0,1 zapisuje dokładnie. Tworzy się go
z **napisu** — z liczby `float` przejąłby jej przybliżenie:

```python
from decimal import Decimal
from fractions import Fraction

print(Decimal("0.1") + Decimal("0.2"))
print(Decimal(0.1))
print(Fraction(1, 3) + Fraction(1, 6))
print(Fraction("0.1") * 3)
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    0.3
    0.1000000000000000055511151231257827021181583404541015625
    1/2
    3/10
    ```

    Drugi wiersz to **dokładna** wartość, którą przechowuje `float`
    zamiast 0,1 — widać, że przybliżenie jest bardzo dobre, ale nie idealne.

| Typ | Liczy | Kiedy go wybrać |
| --- | --- | --- |
| `float` | dwójkowo, 53 bity mantysy, bardzo szybko | obliczenia naukowe i inżynierskie, grafika, gry — tam, gdzie wynik i tak jest przybliżony |
| `Decimal` | dziesiętnie, z ustaloną liczbą cyfr | pieniądze, faktury, podatki — wszędzie, gdzie wynik ma się zgadzać „co do grosza” |
| `Fraction` | dokładnie, jako ułamek zwykły | rachunek na ułamkach, zadania matematyczne; wolny przy długich obliczeniach |
| `int` w groszach | dokładnie, liczby całkowite | najprostsza droga przy kwotach — 19,99 zł zapisujesz jako 1999 |

## Najczęstsze błędy

| Objaw | Przyczyna | Co zrobić |
| --- | --- | --- |
| `0.1 + 0.2 == 0.3` daje `False` | 0,1, 0,2 i 0,3 są w `float` przybliżone, każda inaczej | porównuj przez `math.isclose(a, b)` albo licz w `Decimal` |
| pętla `while x != 1:` z krokiem `x += 0.1` nigdy się nie kończy | `x` przeskakuje obok 1 (0,999…, potem 1,099…) | licz kroki liczbą całkowitą (`for i in range(11): x = i / 10`) albo użyj warunku `x < 1` |
| `Decimal(0.1)` wypisuje długi ogon cyfr | `Decimal` dostał już przybliżoną liczbę `float` | twórz z napisu: `Decimal("0.1")` |
| rozwinięcie 6/8 albo 3/12 wychodzi „okresowe” | sprawdzasz mianownik nieskróconego ułamka | najpierw skróć: `math.gcd` |
| cecha w zapisie IEEE wychodzi ujemna albo za mała o 127 | zapomniany **nadmiar** | cecha zapisana = cecha + 127 (podwójna: + 1023) |
| mantysa ma 24 bity albo przesunięte cyfry | zapisana ukryta jedynka | zapisuj tylko cyfry **po** przecinku postaci `1,xxx` |

## Ćwiczenia

Ćwiczenia 1–3 i 5 są dla wszystkich, 4 jest na ocenę wyższą, a 6 — na
ocenę bardzo dobrą (dopełnienie). Pobierz szkielet z gotowymi testami:
uzupełniasz siedem funkcji, uruchamiasz plik i od razu widzisz, co przechodzi.

[:material-language-python: Szkielet z testami (.py)](../pliki/reprezentacja-szkielet.py){ .md-button .md-button--primary download="reprezentacja-szkielet.py" }

W okienku niżej ten sam szkielet jest już wczytany: uzupełniasz funkcje,
a **▶ Uruchom** wykonuje cały plik razem z testami. Okienko pamięta twój kod
tylko w tej przeglądarce — na koniec lekcji zapisz go przyciskiem
**⤓ Zapisz .py**, bo plik przyda się do karty pracy. Program działający
dłużej niż 10 sekund okienko przerywa.

<div class="py-konsola" data-plik="../../pliki/reprezentacja-szkielet.py"></div>

!!! note "Ćwiczenie 1. Na kartce, zanim usiądziesz do kodu"

    1. Zamień na system dziesiętny: `0,011₂`, `10,101₂`, `1101,11₂`.
    2. Zamień na system dwójkowy: 0,8125, 5,375 i 0,3 (dla 0,3 znajdź okres).
    3. Bez liczenia cyfr: które z ułamków 5/32, 3/14, 9/24, 11/64 mają skończone rozwinięcie dwójkowe?
    4. Zapisz w postaci znormalizowanej 9,5 i 0,078125, podaj ich cechy.
    5. W formacie z 4 cyframi mantysy po przecinku (jak w sekcji 4) oblicz
       `(1,1 · 2²) · (1,1 · 2¹)` oraz `1,0100 · 2³ + 1,1000 · 2⁻¹`. Podaj wyniki
       w postaci znormalizowanej i dziesiętnie, a przy dodawaniu napisz, ile
       wyniku przepadło.

    ??? tip "Podpowiedź 1"

        W punkcie 2 część całkowitą i ułamkową zamieniasz osobno: 5,375 = 5 + 0,375.

    ??? tip "Podpowiedź 2"

        W punkcie 3 skróć ułamki: 9/24 = 3/8. Potem patrz tylko na mianownik.

    ??? tip "Podpowiedź 3"

        0,3 · 2 = 0,6 → 0; 0,6 · 2 = 1,2 → 1; 0,2 · 2 = 0,4 → 0; … — szukaj chwili,
        w której część ułamkowa się powtórzy. 0,078125 = 5/64.

!!! note "Ćwiczenie 2. Rozwinięcie dwójkowe programem"

    Uzupełnij w szkielecie funkcje `dwojkowo` (zadanie 1), `rozwiniecie`
    (zadanie 2) i `skonczone` (zadanie 3). Wszystkie ich testy mają przechodzić.

    ??? tip "Podpowiedź 1"

        `dwojkowo` to dokładnie przykład z sekcji 1 — tyle że cyfrę wyznaczasz
        porównaniem `licznik >= mianownik`, a nie dzieleniem.

    ??? tip "Podpowiedź 2"

        W `rozwiniecie` przed wyznaczeniem cyfry zapisz `gdzie[licznik] = len(cyfry)`.
        Pętla kręci się, dopóki `licznik != 0 and licznik not in gdzie`.

    ??? tip "Podpowiedź 3"

        Po pętli: `licznik == 0` → `return cyfry, ""`; inaczej okres zaczyna się
        od `gdzie[licznik]`: `return cyfry[:p], cyfry[p:]`. W `skonczone` po
        `mianownik //= math.gcd(licznik, mianownik)` dziel mianownik przez 2,
        dopóki jest parzysty, i sprawdź, czy został 1.

!!! note "Ćwiczenie 3. Postać znormalizowana"

    Uzupełnij funkcję `normalizuj` (zadanie 4): z napisu takiego jak `"110.11"`
    ma zwrócić parę `("1.1011", 2)`.

    ??? tip "Podpowiedź 1"

        Usuń kropkę i zapamiętaj, ile cyfr stało przed nią — to jest `len(calk)`.

    ??? tip "Podpowiedź 2"

        Znajdź indeks pierwszej jedynki: `cyfry.index("1")`. Przecinek ma stanąć
        tuż za nią.

    ??? tip "Podpowiedź 3"

        `cecha = len(calk) - pierwsza - 1`, a mantysa to `"1." + reszta`, gdzie
        `reszta = cyfry[pierwsza + 1:].rstrip("0")` (pusta reszta → sama `"1"`).

!!! note "Ćwiczenie 4. IEEE 754 od środka (na ocenę wyższą)"

    1. Na kartce zapisz 13,25 w pojedynczej i w podwójnej precyzji. Podwójna
       ma cechę na 11 bitach z nadmiarem 1023 i 52 bity mantysy — wynik podaj
       także szesnastkowo. Sprawdź w konsoli: `struct.pack(">f", 13.25).hex()`
       i `struct.pack(">d", 13.25).hex()`.
    2. Uzupełnij `pojedyncza` (zadanie 5) i `z_pojedynczej` (zadanie 6). Potem
       uruchom w konsoli `print(pojedyncza(0.1))` i `print(bity_struct(0.1))`
       i porównaj ostatnie bity.
    3. **Zmienione warunki.** Format połówkowej precyzji ma 16 bitów: znak (1),
       cecha (5, nadmiar 15) i mantysa (10). Zapisz w nim −6,75 i sprawdź:
       `struct.pack(">e", -6.75).hex()`.

    ??? tip "Podpowiedź 1"

        W `pojedyncza`: dziel |x| przez 2 albo mnóż przez 2, aż `1 <= x < 2`,
        licząc cechę. Potem odejmij ukrytą jedynkę.

    ??? tip "Podpowiedź 2"

        Mantysę wyznaczasz jak cyfry ułamka w sekcji 1: 23 razy pomnóż przez 2
        i zapisz cyfrę. Cechę zapisz jako `format(cecha + 127, "08b")`.

    ??? tip "Podpowiedź 3"

        W `z_pojedynczej`: `b = bity.replace(" ", "")`, `cecha = int(b[1:9], 2)`,
        `mantysa = int(b[9:], 2)`, a wartość to
        `(1 + mantysa / 2 ** 23) * 2 ** (cecha - 127)` z minusem, gdy `b[0] == "1"`.

!!! note "Ćwiczenie 5. Faktura co do grosza"

    Uzupełnij `suma_cen` (zadanie 7). Potem w konsoli porównaj z tym, co da
    `float`: dodaj w pętli `for` tysiąc razy `0.01` do zmiennej `suma = 0.0`
    i wypisz wynik.

    Na koniec oblicz `2/3 − 1/2 − 1/6` dwa razy: na liczbach `float`
    (`2 / 3 - 1 / 2 - 1 / 6`) i na `Fraction`. Który wynik jest prawdziwy
    i skąd się wziął drugi?

    ??? tip "Podpowiedź 1"

        Każdą cenę zamień na `Decimal` — z napisu, tak jak jest w liście.

    ??? tip "Podpowiedź 2"

        `sum` działa też na liczbach `Decimal`: `sum(Decimal(c) for c in ceny)`.

    ??? tip "Podpowiedź 3"

        Do napisu z dwoma miejscami po przecinku: `f"{suma:.2f}"`.

!!! note "Ćwiczenie 6. Pętla, która nie chce się skończyć (dopełnienie)"

    Przeczytaj program, ale **nie uruchamiaj
    go** (w okienku przerwie go limit 10 sekund):

    ```python
    x = 0
    while x != 1:
        x += 0.1
        print(x)
    ```

    1. Wyjaśnij, dlaczego pętla się nie kończy. Wskaż wartości `x` tuż przed
       i tuż po „miejscu”, w którym powinna się zatrzymać.
    2. Popraw program na dwa sposoby: tak, żeby wypisał dokładnie 0.1, 0.2, …, 1.0
       (bez ogonów cyfr), i tak, żeby liczył na `Fraction`.
    3. Który sposób wybrałbyś w programie sterującym robotem, który ma zrobić
       dziesięć kroków po 0,1 m? Uzasadnij.
    4. Dobierz typ — `float`, `Decimal`, `Fraction` albo `int` w groszach — do
       czterech programów: saldo konta w aplikacji banku, lot piłki w grze,
       wynik działań na ułamkach zwykłych w zadaniu z matematyki, kasa fiskalna
       w sklepiku szkolnym. Każdy wybór uzasadnij jednym zdaniem.

    ??? tip "Podpowiedź 1"

        Dopisz warunek awaryjny (np. `and x < 2`) i uruchom — zobaczysz, jakie
        wartości przyjmuje `x`.

    ??? tip "Podpowiedź 2"

        Zamiast dodawać ułamek, licz kroki liczbą całkowitą: `for i in range(1, 11):`
        i wyznaczaj `x = i / 10`.

    ??? tip "Podpowiedź 3"

        `x = Fraction(0)`, `krok = Fraction(1, 10)` — warunek `x != 1` zadziała,
        bo `Fraction` liczy dokładnie. Wypisuj `float(x)`.

## Sprawdź się

<div class="quiz" markdown="0">
<script type="application/json">
[
  {
    "pytanie": "Ile wynosi 0,101₂ w systemie dziesiętnym?",
    "opcje": ["0,625", "0,101", "0,5", "0,75"],
    "poprawna": 0,
    "wyjasnienie": "0,5 + 0,125 = 0,625. Cyfra po przecinku w systemie dwójkowym to połówka, druga — ćwiartka, trzecia — ósemka."
  },
  {
    "pytanie": "Który ułamek ma skończone rozwinięcie dwójkowe?",
    "opcje": ["1/10", "1/3", "3/12", "2/5"],
    "poprawna": 2,
    "wyjasnienie": "3/12 = 1/4, a 4 to potęga dwójki. Pozostałe po skróceniu mają w mianowniku 5 albo 3."
  },
  {
    "pytanie": "Jak wygląda rozwinięcie dwójkowe liczby 0,1?",
    "opcje": ["0,1₂", "0,0001₂", "0,(01)₂", "0,0(0011)₂"],
    "poprawna": 3,
    "wyjasnienie": "Mnożąc 0,1 przez 2, dostajesz kolejno 0,2; 0,4; 0,8; 1,6; 1,2 — i część ułamkowa 0,2 wraca. Okres to 0011."
  },
  {
    "pytanie": "Jaka jest postać znormalizowana liczby 6,75 = 110,11₂?",
    "opcje": ["0,11011 · 2³", "1,1011 · 2²", "11,011 · 2¹", "1,1011 · 2⁻²"],
    "poprawna": 1,
    "wyjasnienie": "Przecinek przesuwasz o dwa miejsca w lewo, aż przed nim zostanie jedna jedynka — cecha rośnie o 2."
  },
  {
    "pytanie": "Liczba w pojedynczej precyzji ma cechę równą −3. Co jest zapisane w 8 bitach cechy?",
    "opcje": ["11111101 (−3 w U2)", "00000011", "01111100 (124)", "10000011"],
    "poprawna": 2,
    "wyjasnienie": "Kod z nadmiarem: do cechy dodaje się 127, więc −3 + 127 = 124 = 01111100₂. Cechy nie zapisuje się w U2."
  },
  {
    "pytanie": "Ile bitów mantysy zapisuje się w liczbie pojedynczej precyzji i dlaczego liczba ma mimo to 24 cyfry znaczące?",
    "opcje": ["23 — bo jedynki przed przecinkiem się nie zapisuje", "24 — wszystkie cyfry są zapisane", "32 — bo cała liczba ma 32 bity", "8 — bo tyle ma cecha"],
    "poprawna": 0,
    "wyjasnienie": "W postaci znormalizowanej przed przecinkiem zawsze stoi 1, więc standard jej nie zapisuje (ukryta jedynka). 23 zapisane bity + ukryta jedynka = 24 cyfry."
  },
  {
    "pytanie": "Co wypisze print(0.1 + 0.2 == 0.3)?",
    "opcje": ["True", "False", "0.3", "Błąd typu"],
    "poprawna": 1,
    "wyjasnienie": "0.1 + 0.2 daje 0.30000000000000004 — to nie ta sama liczba float co 0.3. Liczby zmiennoprzecinkowe porównuje się przez math.isclose."
  },
  {
    "pytanie": "Program sklepu sumuje ceny. Który zapis daje wynik dokładny co do grosza?",
    "opcje": ["sum([19.99, 0.01])", "Decimal(19.99) + Decimal(0.01)", "float('19.99') + float('0.01')", "Decimal('19.99') + Decimal('0.01')"],
    "poprawna": 3,
    "wyjasnienie": "Decimal trzeba tworzyć z napisu. Decimal(19.99) dostaje już przybliżoną liczbę float i przenosi jej błąd."
  },
  {
    "pytanie": "Dlaczego w zapisie stałoprzecinkowym 4 + 4 bity nie da się dokładnie zapisać 0,1?",
    "opcje": ["Bo 0,1 jest za duże", "Bo zapis stałoprzecinkowy nie ma części ułamkowej", "Bo 0,1 ma okresowe rozwinięcie dwójkowe, a krok zapisu to 1/16", "Bo zabrakło bitu znaku"],
    "poprawna": 2,
    "wyjasnienie": "W tym zapisie są tylko wielokrotności 0,0625. 0,1 nie jest żadną z nich — najbliżej leży 0,125."
  },
  {
    "pytanie": "Do liczby 1,0000 · 2⁵ dodajesz 1,1000 · 2⁰ w formacie z 4 cyframi mantysy po przecinku. Co wyjdzie?",
    "opcje": ["33,5", "1,0000 · 2⁵, czyli 32", "1,0001 · 2⁵", "Błąd przepełnienia"],
    "poprawna": 1,
    "wyjasnienie": "Po wyrównaniu cech druga liczba to 0,000011 · 2⁵, a w mantysie mieszczą się tylko 4 cyfry po przecinku — przepada w całości."
  }
]
</script>
</div>

## Karta pracy

Wypełnij kartę na tej stronie, a potem pobierz gotowy dokument Worda i oddaj
go przez **Zadania domowe w dzienniku VULCAN**. Przewidywania wpisuj
**przed** uruchomieniem kodu, a wyniki i wnioski — po wykonaniu.

<div class="kp-podsumowanie" data-karta="reprezentacja-liczb"></div>

<span id="karta" class="kp-kotwica"></span>

???+ karta "Rozwiń kartę pracy"

    <div class="karta-pracy" data-karta="reprezentacja-liczb"></div>

---

*Standard IEEE 754 przyjęto w 1985 r.; jego głównym architektem był
William Kahan. Zapisy bitów, wartości i wyniki programów
na tej stronie sprawdzono w Pythonie (CPython 3.13 i Pyodide w okienkach
tej strony) w listopadzie 2026 r.*

Poprzedni temat: [Wiesz, umiesz, zdasz — podsumowanie działu II](wiesz-umiesz-zdasz-2.md).
Następny temat: [Wyszukiwanie wzorca w tekście](wyszukiwanie-wzorca.md).
