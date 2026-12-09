# Systemy liczbowe i reprezentacja danych w komputerze

!!! abstract "O tym temacie"

    **3 godziny lekcyjne** · Dział VI. Algorytmika i programowanie w języku
    Python · podstawa programowa **I.2, I.3, II.1, II.3**

    Adres IP `192.168.1.255`, kolor `#FF8000`, plik zdjęcia, który zajmuje
    6 MB, i litera `ą`, która „zjada” dwa bajty — wszystko to są liczby
    zapisane w **systemie dwójkowym**. W tym temacie zobaczysz, jak działa
    pozycyjny system liczbowy, dlaczego informatycy lubią system szesnastkowy
    i jak komputer zapisuje tekst, kolory i obrazy. Algorytmy zamiany między
    systemami napiszesz sam w następnym temacie — tu poznajesz zasadę
    i narzędzia, które Python ma wbudowane.

    ??? abstract "Plan trzech lekcji"

        | Lekcja | Sekcje | Ćwiczenia |
        | :---: | --- | --- |
        | 1 | 1–3: bit i bajt, system pozycyjny, system dwójkowy | 1–2 |
        | 2 | 4–5: systemy ósemkowy i szesnastkowy, zakresy liczb na n bitach | 3 |
        | 3 | 6–7: tekst, kolory i obrazy w komputerze | 4–5 |

??? rozgrzewka "Na rozgrzewkę — 3 minuty, bez zaglądania"

    Odpowiedz w zeszycie, zanim zaczniesz nowy temat. Odpowiedzi rozwiń
    dopiero wtedy, gdy wszyscy skończą — nie liczą się do oceny.

    1. **Z poprzedniej lekcji.** Co wypisze `print(2027 % 10, 2027 // 10)`?
    2. **Sprzed kilku tygodni.** Dlaczego w arkuszu i w programie `0,1 + 0,2` nie daje dokładnie `0,3`?
    3. **Z dawniejszych tematów.** Ile bitów ma adres IPv4 i z ilu liczb składa się jego zapis z kropkami?

    ??? success "Odpowiedzi"

        1. `7 202` — reszta z dzielenia przez 10 to ostatnia cyfra, dzielenie całkowite ją odcina.
        2. Komputer zapisuje liczby dwójkowo, a `0,1` nie ma skończonego zapisu dwójkowego — jest zaokrąglana. Dziś zobaczysz, czym jest ten zapis.
        3. 32 bity, cztery liczby od 0 do 255 — po 8 bitów każda. Dziś dowiesz się, skąd akurat 255.

!!! success "Kryteria sukcesu — sprawdź się na koniec tematu"

    Po tym temacie:

    1. Wyjaśnię, czym jest system pozycyjny, i zamienię liczbę dwójkową, ósemkową i szesnastkową na dziesiętną, licząc wagi pozycji.
    2. Policzę, ile różnych wartości da się zapisać na `n` bitach i jaki jest zakres liczb.
    3. Zamienię liczbę dwójkową na szesnastkową i odwrotnie, grupując bity po cztery.
    4. Wyjaśnię, jak komputer zapisuje tekst (ASCII, Unicode, UTF-8), kolor RGB i obraz rastrowy.
    5. Użyję w Pythonie `bin()`, `hex()`, `int(napis, podstawa)`, `ord()`, `chr()` do sprawdzenia obliczeń.

!!! tip "Przykłady uruchomisz na tej stronie"

    Pod przykładami są okienka z Pythonem: zmień kod i kliknij **▶ Uruchom**
    (albo ++ctrl+enter++). **Zanim klikniesz, przewiduj** wynik — sprawdzisz
    go w ramce „Przewiduj, potem sprawdź wynik”. W ćwiczeniach przycisk
    **✓ Sprawdź** uruchamia twój program na kilku zestawach danych.

---

## 1. Bit i bajt

Pamięć komputera składa się z elementów, które mają tylko dwa stany:
naładowany albo nie, namagnesowany w jedną albo drugą stronę, przepuszcza
prąd albo nie. Jeden taki element przechowuje **bit** — cyfrę `0` albo `1`.
Osiem bitów to **bajt**.

| Jednostka | Ile | Uwagi |
| --- | --- | --- |
| bit (b) | 0 albo 1 | prędkość łącza podaje się w bitach: 300 Mb/s |
| bajt (B) | 8 bitów | rozmiar pliku podaje się w bajtach |
| kilobajt (kB) | 1000 B | przedrostki układu SI: kilo = 1000 |
| kibibajt (KiB) | 1024 B | przedrostki dwójkowe: kibi = 2¹⁰ |
| megabajt (MB) / mebibajt (MiB) | 1 000 000 B / 1 048 576 B | system operacyjny często pisze „MB”, a liczy w MiB |

Ta różnica tłumaczy, dlaczego dysk „1 TB” system pokazuje jako około
931 GB: producent liczy w potęgach 10, a system — w potęgach 2.

---

## 2. System pozycyjny

W zapisie `2027` cyfra `2` znaczy raz „dwa tysiące”, a raz „dwadzieścia”
— zależnie od **pozycji**. Każda pozycja ma **wagę**: kolejną potęgę
**podstawy** systemu. W systemie dziesiętnym podstawa to 10:

```text
2027 = 2·10³ + 0·10² + 2·10¹ + 7·10⁰ = 2000 + 0 + 20 + 7
```

Ta sama zasada działa dla każdej podstawy `p ≥ 2`. Cyfry są wtedy od `0`
do `p − 1`, a wagi to `p⁰, p¹, p², …` licząc **od prawej**. Gdy podstawa nie
jest oczywista, zapisujemy ją w indeksie: `1011₂`, `17₈`, `FF₁₆`.

---

## 3. System dwójkowy

Podstawa 2, cyfry `0` i `1`, wagi `1, 2, 4, 8, 16, 32, 64, 128, …`.
Żeby zamienić liczbę dwójkową na dziesiętną, **dodaj wagi pozycji, na których
stoi jedynka**:

| waga | 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `11001010₂` | 1 | 1 | 0 | 0 | 1 | 0 | 1 | 0 |

`128 + 64 + 8 + 2 = 202`.

Python rozumie zapis dwójkowy z przedrostkiem `0b` i umie zamieniać w obie
strony:

```python
print(0b11001010)
print(bin(13))
print(int("1011", 2))
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    202
    0b1101
    11
    ```

    `bin()` zwraca **napis** z przedrostkiem `0b`. `int(napis, 2)` czyta
    napis jako liczbę dwójkową.

!!! example "Przewiduj"

    Jak wygląda w systemie dwójkowym liczba o jeden mniejsza od `10000000₂`?

    ??? success "Przewiduj, potem sprawdź wynik"

        `1111111₂` (siedem jedynek), czyli 127. Tak samo jak w dziesiętnym:
        `1000 − 1 = 999` — wszystkie cyfry stają się największą cyfrą systemu.

---

## 4. Systemy ósemkowy i szesnastkowy

Długie ciągi zer i jedynek trudno czytać. Dlatego informatycy używają
systemów, których podstawa jest potęgą dwójki: **ósemkowego** (`8 = 2³`)
i **szesnastkowego** (`16 = 2⁴`). W szesnastkowym brakuje cyfr powyżej 9,
więc używa się liter:

| dziesiętnie | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| szesnastkowo | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | A | B | C | D | E | F |
| dwójkowo | 0000 | 0001 | 0010 | 0011 | 0100 | 0101 | 0110 | 0111 | 1000 | 1001 | 1010 | 1011 | 1100 | 1101 | 1110 | 1111 |

Jedna cyfra szesnastkowa to **dokładnie cztery bity**. Zamiana dwójkowy ↔
szesnastkowy nie wymaga więc żadnych obliczeń — grupujesz bity po cztery
**od prawej** i zamieniasz każdą grupę według tabeli:

```text
1011 0110 1111₂  →  B 6 F  →  B6F₁₆
```

Dla ósemkowego grupujesz bity po trzy: `101 101 111₂ = 557₈`.

```python
print(hex(255), oct(8))
print(0x1F, int("B6F", 16))
print(format(2027, "b"), format(2027, "o"), format(2027, "X"))
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    0xff 0o10
    31 2927
    11111101011 3753 7EB
    ```

    `format(n, "b")`, `"o"`, `"X"` dają zapis bez przedrostka — przydatne,
    gdy wynik ma wyglądać „czysto”. `"x"` daje małe litery, `"X"` — wielkie.

Gdzie spotkasz system szesnastkowy: adresy MAC (`3C-52-82-0A-11-F7`),
adresy IPv6, kolory na stronach WWW (`#FF8000`), kody znaków Unicode
(`U+0105`), komunikaty błędów z adresami w pamięci.

---

## 5. Ile liczb mieści się na n bitach

Na jednym bicie zapiszesz 2 wartości, na dwóch — 4 (`00`, `01`, `10`, `11`),
na trzech — 8. Każdy kolejny bit **podwaja** liczbę możliwości:

| bity | różnych wartości | zakres liczb naturalnych | przykład |
| :---: | ---: | --- | --- |
| 8 | 2⁸ = 256 | 0 … 255 | jedna liczba w adresie IPv4, jedna składowa koloru |
| 16 | 2¹⁶ = 65 536 | 0 … 65 535 | numer portu TCP/UDP |
| 32 | 2³² = 4 294 967 296 | 0 … 4 294 967 295 | cały adres IPv4 |

Ogólnie: **na `n` bitach mieści się `2ⁿ` wartości, od 0 do `2ⁿ − 1`**.
Stąd odpowiedź z rozgrzewki — 255 to `2⁸ − 1`, największa liczba na
ośmiu bitach.

!!! example "Przewiduj"

    Ile bitów potrzeba, żeby każdemu z 30 uczniów klasy nadać inny numer?

    ??? success "Przewiduj, potem sprawdź wynik"

        **5 bitów**: 2⁴ = 16 to za mało, 2⁵ = 32 wystarczy.

---

## 6. Tekst w komputerze

Komputer nie przechowuje liter — przechowuje **numery** liter według
umówionej tabeli. Pierwsza powszechna tabela to **ASCII**: 128 znaków
(7 bitów) — litery łacińskie bez ogonków, cyfry, znaki interpunkcyjne
i znaki sterujące. `A` ma numer 65, `a` — 97, cyfra `0` — 48, spacja — 32.

Polskich liter, cyrylicy, chińskich znaków i emoji w ASCII nie ma.
Rozwiązaniem jest **Unicode** — jedna tabela dla wszystkich pism świata,
z numerami (tzw. punktami kodowymi) zapisywanymi szesnastkowo: `ą` to
`U+0105`. Najpopularniejszy sposób zapisania tych numerów w bajtach to
**UTF-8**: znaki z ASCII zajmują 1 bajt, polskie litery 2, symbol euro 3,
a emoji 4.

```python
print(ord("A"), ord("a"), chr(66))
print(ord("ą"), hex(ord("ą")))
print(len("zażółć"), len("zażółć".encode("utf-8")))
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    65 97 B
    261 0x105
    6 10
    ```

    `ord()` daje numer znaku, `chr()` — znak o numerze. Napis `zażółć` ma
    6 znaków, ale w UTF-8 zajmuje 10 bajtów: `z` i `a` po jednym, cztery
    polskie litery po dwa.

!!! info "Krzaczki zamiast liter"

    Gdy plik zapisany w UTF-8 otworzysz jako tekst w innym kodowaniu (np.
    Windows-1250), każda polska litera — dwa bajty — wyświetli się jako dwa
    dziwne znaki: `zaĹĽĂłĹ‚Ä‡`. To samo zjawisko widziałeś przy imporcie CSV
    do arkusza: dlatego wybierałeś kodowanie UTF-8.

---

## 7. Kolory i obrazy

Kolor na ekranie to mieszanka trzech składowych: **czerwonej, zielonej
i niebieskiej** (RGB), każda na 8 bitach, czyli od 0 do 255. W CSS kolor
zapisuje się szesnastkowo: dwie cyfry na składową.

```text
#FF8000  →  FF = 255 (R), 80 = 128 (G), 00 = 0 (B)  →  pomarańczowy
```

Kolor zajmuje 3 · 8 = **24 bity**, więc kolorów jest `2²⁴ = 16 777 216`.

**Obraz rastrowy** to prostokątna siatka pikseli, a każdy piksel to jeden
kolor. Rozmiar obrazu bez kompresji:

```text
rozmiar w bitach = szerokość · wysokość · liczba bitów na piksel
```

Zdjęcie Full HD (1920 × 1080) w kolorze 24-bitowym zajmuje
`1920 · 1080 · 24 = 49 766 400` bitów, czyli **6 220 800 bajtów** — około
5,9 MiB. Plik JPG tego samego zdjęcia jest kilka razy mniejszy, bo jest
skompresowany.

!!! warning "Najczęstsze błędy"

    | Objaw | Przyczyna | Co zrobić |
    | --- | --- | --- |
    | `1011₂` policzone jako 13 | wagi liczone od lewej | wagi rosną **od prawej**: 1, 2, 4, 8 |
    | grupy szesnastkowe nie pasują | bity grupowane od lewej | grupuj od prawej, z lewej dopisz zera |
    | `int("12", 2)` → `ValueError` | cyfra 2 nie istnieje w systemie dwójkowym | cyfry systemu o podstawie p: od 0 do p − 1 |
    | „na 8 bitach do 256” | pomylona liczba wartości z największą liczbą | wartości jest 2ⁿ, największa to 2ⁿ − 1 |
    | rozmiar obrazu 8 razy za duży | bity pomylone z bajtami | podziel liczbę bitów przez 8 |
    | `len(napis)` jako rozmiar pliku | znaki pomylone z bajtami | `len(napis.encode("utf-8"))` |

---

## Ćwiczenia

Minimum dla wszystkich: ćwiczenia 1–3. Ćwiczenie 4 — na ocenę dobrą,
ćwiczenie 5 — na bardzo dobrą. Obliczenia z ćwiczenia 1 rób na kartce,
dopiero potem sprawdzaj w Pythonie.

!!! note "Ćwiczenie 1. Na kartce"

    1. Zamień na system dziesiętny: `101101₂`, `11111111₂`, `777₈`, `2A₁₆`, `FFFF₁₆`.
    2. Zamień na szesnastkowy, grupując bity: `11010110₂`, `1011111₂`, `100000000₂`.
    3. Zamień na dwójkowy: `C3₁₆`, `7F₁₆`.
    4. Ile różnych wartości zapiszesz na 10 bitach? Jaka jest największa liczba naturalna na 12 bitach?

!!! note "Ćwiczenie 2. Jedna liczba, trzy zapisy"

    Program wczytuje liczbę naturalną i wypisuje w jednym wierszu jej zapis
    dwójkowy, ósemkowy i szesnastkowy (wielkie litery), **bez przedrostków**,
    oddzielone spacjami. Dla 2027: `11111101011 3753 7EB`.

    ```python
    n = int(input())
    # TODO
    print(bin(n))
    ```

    <div class="py-konsola" data-nazwa="sys-cw2.py" data-wejscie="2027"><script type="application/json" class="py-testy">[
     {"wejscie": "2027", "wynik": "11111101011 3753 7EB"},
     {"wejscie": "255", "wynik": "11111111 377 FF"},
     {"wejscie": "8", "wynik": "1000 10 8"},
     {"wejscie": "0", "wynik": "0 0 0"}
    ]</script></div>

    ??? tip "Podpowiedź 1"

        `bin(n)` daje napis z `0b` na początku — to jest problem do rozwiązania.

    ??? tip "Podpowiedź 2"

        Sekcja 4: `format(n, "b")` zapisuje liczbę bez przedrostka. Jaki znak daje wielkie litery szesnastkowe?

    ??? tip "Podpowiedź 3"

        `print(format(n, "b"), format(n, "o"), format(n, "X"))`

!!! note "Ćwiczenie 3. Rozmiar obrazu"

    Program wczytuje szerokość, wysokość (w pikselach) i liczbę bitów na
    piksel — każdą w osobnym wierszu — i wypisuje rozmiar obrazu bez
    kompresji **w bajtach**. Liczba bitów na piksel jest wielokrotnością 8.

    ```python
    szer = int(input())
    wys = int(input())
    bpp = int(input())
    # TODO
    ```

    <div class="py-konsola" data-nazwa="sys-cw3.py" data-wejscie="1920&#10;1080&#10;24"><script type="application/json" class="py-testy">[
     {"wejscie": "1920\n1080\n24", "wynik": "6220800"},
     {"wejscie": "800\n600\n8", "wynik": "480000"},
     {"wejscie": "100\n100\n32", "wynik": "40000"}
    ]</script></div>

    ??? tip "Podpowiedź 1"

        Wzór z sekcji 7 daje bity. Ile bitów ma bajt?

    ??? tip "Podpowiedź 2"

        Dziel operatorem `//`, żeby wynik był liczbą całkowitą, a nie `6220800.0`.

    ??? tip "Podpowiedź 3"

        `print(szer * wys * bpp // 8)`

!!! note "Ćwiczenie 4. Znaki i bajty (na ocenę dobrą)"

    Program wczytuje jeden wiersz tekstu i wypisuje w jednym wierszu: liczbę
    znaków, liczbę bajtów w UTF-8 i liczbę znaków spoza ASCII (o numerze
    większym niż 127), oddzielone spacjami.

    ```python
    tekst = input()
    # TODO
    ```

    <div class="py-konsola" data-nazwa="sys-cw4.py" data-wejscie="zażółć gęślą jaźń"><script type="application/json" class="py-testy">[
     {"wejscie": "zażółć gęślą jaźń", "wynik": "17 26 9"},
     {"wejscie": "Python", "wynik": "6 6 0"},
     {"wejscie": "cena 5€", "wynik": "7 9 1"}
    ]</script></div>

    ??? tip "Podpowiedź 1"

        Pierwsze dwie liczby dają `len()` — raz napisu, raz napisu zamienionego na bajty.

    ??? tip "Podpowiedź 2"

        Znaki spoza ASCII policzysz pętlą `for znak in tekst:` i warunkiem na `ord(znak)`.

    ??? tip "Podpowiedź 3"

        `ile = 0`, w pętli `if ord(znak) > 127: ile = ile + 1`, na końcu
        `print(len(tekst), len(tekst.encode("utf-8")), ile)`.

    W karcie pracy wyjaśnij, skąd w pierwszym teście 26 bajtów.

!!! note "Ćwiczenie 5. Kolor z CSS (na ocenę bardzo dobrą)"

    Program wczytuje kolor w zapisie CSS, np. `#FF8000`, i wypisuje jego
    składowe R, G, B dziesiętnie, oddzielone spacjami: `255 128 0`. Litery
    mogą być małe albo wielkie.

    ```python
    kolor = input()
    # TODO
    ```

    <div class="py-konsola" data-nazwa="sys-cw5.py" data-wejscie="#FF8000"><script type="application/json" class="py-testy">[
     {"wejscie": "#FF8000", "wynik": "255 128 0"},
     {"wejscie": "#ffffff", "wynik": "255 255 255"},
     {"wejscie": "#1e90ff", "wynik": "30 144 255"},
     {"wejscie": "#000000", "wynik": "0 0 0"}
    ]</script></div>

    ??? tip "Podpowiedź 1"

        Napis da się kroić: `kolor[1:3]` to znaki na pozycjach 1 i 2.

    ??? tip "Podpowiedź 2"

        `int(napis, 16)` zamieni dwie cyfry szesnastkowe na liczbę — i nie przejmuje się wielkością liter.

    ??? tip "Podpowiedź 3"

        `r = int(kolor[1:3], 16)`, tak samo `g` z `kolor[3:5]` i `b` z `kolor[5:7]`, potem `print(r, g, b)`.

## Sprawdź się

<div class="quiz" markdown="0">
<script type="application/json">
[
 {
  "pytanie": "Ile to jest 101101₂ w systemie dziesiętnym?",
  "odpowiedz": ["45"],
  "wyjasnienie": "Jedynki stoją na pozycjach o wagach 32, 8, 4 i 1: 32 + 8 + 4 + 1 = 45."
 },
 {
  "pytanie": "Ile różnych wartości można zapisać na 8 bitach?",
  "opcje": ["8", "255", "256", "512"],
  "poprawna": 2,
  "wyjasnienie": "Każdy bit podwaja liczbę możliwości: 2⁸ = 256. Największa liczba to 255, bo zaczynamy od zera — stąd częsta pomyłka."
 },
 {
  "pytanie": "Jak zapisać 11010110₂ w systemie szesnastkowym?",
  "opcje": ["D6", "6D", "C6", "214"],
  "poprawna": 0,
  "wyjasnienie": "Grupy od prawej: 1101 = D, 0110 = 6. 214 to wartość dziesiętna, a 6D — grupy odczytane w odwrotnej kolejności."
 },
 {
  "pytanie": "Dlaczego informatycy używają systemu szesnastkowego?",
  "opcje": [
   "Bo procesor liczy w systemie szesnastkowym",
   "Bo jedna cyfra szesnastkowa to dokładnie 4 bity — zapis jest krótki i łatwo zamienia się na dwójkowy",
   "Bo zajmuje mniej pamięci niż zapis dwójkowy",
   "Bo system dziesiętny nie nadaje się do komputerów"
  ],
  "poprawna": 1,
  "wyjasnienie": "Procesor przechowuje tylko bity. System szesnastkowy to wygodny dla człowieka zapis tych bitów — w pamięci liczba zajmuje tyle samo niezależnie od tego, jak ją wypisujemy."
 },
 {
  "pytanie": "Co wypisze print(int(\"17\", 8))?",
  "odpowiedz": ["15"],
  "wyjasnienie": "17₈ = 1 · 8 + 7 = 15. Drugi argument int() to podstawa systemu, w którym zapisany jest napis."
 },
 {
  "pytanie": "Ile bajtów zajmuje w UTF-8 słowo „ćma”?",
  "opcje": ["3", "4", "6", "2"],
  "poprawna": 1,
  "wyjasnienie": "ć to polska litera — 2 bajty, m i a są w ASCII — po 1 bajcie. Razem 4. Znaków jest 3, stąd kusząca odpowiedź."
 },
 {
  "pytanie": "Jaki kolor opisuje zapis #00FF00?",
  "opcje": ["Czerwony", "Zielony", "Niebieski", "Biały"],
  "poprawna": 1,
  "wyjasnienie": "Kolejność składowych to R, G, B. Tu R = 0, G = FF = 255, B = 0 — czysty zielony. Biały to #FFFFFF."
 },
 {
  "pytanie": "Obraz ma 1000 × 1000 pikseli, 8 bitów na piksel, bez kompresji. Ile zajmuje?",
  "opcje": ["8 000 000 bajtów", "1 000 000 bajtów", "125 000 bajtów", "1 000 bajtów"],
  "poprawna": 1,
  "wyjasnienie": "1000 · 1000 · 8 = 8 000 000 bitów, a to po podzieleniu przez 8 daje 1 000 000 bajtów. 8 000 000 to wynik w bitach."
 }
]
</script>
</div>

## Karta pracy

Wypełnij kartę na tej stronie, a potem pobierz gotowy dokument Worda i oddaj
go przez **Zadania domowe w dzienniku VULCAN** — termin: najbliższa lekcja.
Do zrzutów ekranu wystarczy klawisz ++print-screen++ albo ++win+shift+s++.

<div class="kp-podsumowanie" data-karta="systemy-liczbowe"></div>

<span id="karta" class="kp-kotwica"></span>

???+ karta "Rozwiń kartę pracy"

    <div class="karta-pracy" data-karta="systemy-liczbowe"></div>

---

*Numery znaków i liczby bajtów w UTF-8 sprawdzono w Pythonie 3 w grudniu
2026 r. (funkcje `ord()` i `str.encode()`).*

Poprzedni temat: [Od problemu do programu](od-problemu-do-programu.md) ·
następny: [Algorytmy zamiany reprezentacji liczb](zamiana-systemow-liczbowych.md).
