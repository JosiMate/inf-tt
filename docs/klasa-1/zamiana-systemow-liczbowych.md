# Algorytmy zamiany reprezentacji liczb między systemami liczbowymi

!!! abstract "O tym temacie"

    **3 godziny lekcyjne** · Dział VI. Algorytmika i programowanie w języku
    Python · podstawa programowa **I.2a, I.3, II.1, II.3**

    W poprzednim temacie zamiany robiły za ciebie `bin()`, `hex()`
    i `int(napis, 2)`. Teraz napiszesz je sam — i zobaczysz, że wystarczą
    dwa krótkie algorytmy: **schemat Hornera** (z dowolnego systemu na
    dziesiętny) i **dzielenie z resztą** (z dziesiętnego na dowolny). Oba są
    klasykami matury z informatyki, a drugi wyjaśni ci wreszcie, dlaczego
    `0,1` nie ma dokładnego zapisu w komputerze.

    ??? abstract "Plan trzech lekcji"

        | Lekcja | Sekcje | Ćwiczenia |
        | :---: | --- | --- |
        | 1 | 1–2: z dowolnego systemu na dziesiętny, schemat Hornera | 1–2 |
        | 2 | 3–4: z dziesiętnego na dowolny, cyfry powyżej 9, zamiana p → q | 3–4 |
        | 3 | 5–6: skróty między systemami 2, 8, 16, ułamki dwójkowe | 5–6 |

??? rozgrzewka "Na rozgrzewkę — 3 minuty, bez zaglądania"

    Odpowiedz w zeszycie, zanim zaczniesz nowy temat. Odpowiedzi rozwiń
    dopiero wtedy, gdy wszyscy skończą — nie liczą się do oceny.

    1. **Z poprzedniej lekcji.** Ile to jest `2A₁₆` w systemie dziesiętnym?
    2. **Sprzed kilku tygodni.** Co robi pętla `while n > 0: n = n // 10` i ile razy się wykona dla `n = 2027`?
    3. **Z dawniejszych tematów.** Maska `255.255.255.0` to prefiks `/24`. Skąd liczba 24?

    ??? success "Odpowiedzi"

        1. 42 = 2 · 16 + 10.
        2. Odcina cyfry liczby od końca, aż zostanie 0 — wykona się 4 razy, tyle, ile cyfr ma liczba. Dziś zamiast przez 10 będziesz dzielić przez 2.
        3. Każde `255` to osiem jedynek dwójkowo (`11111111₂`), a są trzy takie liczby: 3 · 8 = 24 jedynki.

!!! success "Kryteria sukcesu — sprawdź się na koniec tematu"

    Po tym temacie:

    1. Zamienię liczbę z systemu o podstawie od 2 do 16 na dziesiętny schematem Hornera — na kartce i funkcją w Pythonie.
    2. Zamienię liczbę dziesiętną na system o dowolnej podstawie, dzieląc z resztą, i wyjaśnię, dlaczego reszty czyta się od końca.
    3. Obsłużę cyfry powyżej 9 za pomocą napisu `CYFRY` i metody `index()`.
    4. Złożę dwie funkcje w trzecią, która zamienia liczbę z systemu `p` na system `q`.
    5. Zamienię liczbę między systemami 2, 8 i 16 przez grupowanie bitów, bez obliczeń dziesiętnych.
    6. Zapiszę ułamek dwójkowo metodą mnożenia przez 2 i wyjaśnię, dlaczego `0,1` nie ma skończonego zapisu.

!!! tip "Przykłady uruchomisz na tej stronie"

    Pod przykładami są okienka z Pythonem: zmień kod i kliknij **▶ Uruchom**
    (albo ++ctrl+enter++). **Zanim klikniesz, przewiduj** wynik — sprawdzisz
    go w ramce „Przewiduj, potem sprawdź wynik”. Pod ćwiczeniami są
    podpowiedzi; odsłaniaj je po kolei, dopiero gdy utkniesz.

---

## 1. Z dowolnego systemu na dziesiętny

Znasz już sposób z wagami: `101101₂ = 32 + 8 + 4 + 1 = 45`. Żeby zapisać go
algorytmem, trzeba przejść po cyfrach i przy każdej policzyć potęgę
podstawy. Da się prościej.

Spójrz, co się dzieje, gdy czytasz liczbę dziesiętną `2027` od lewej
i dopisujesz kolejne cyfry: `2` → `20` → `202` → `2027`. **Dopisanie cyfry
z prawej to pomnożenie dotychczasowej liczby przez 10 i dodanie tej cyfry.**
To samo działa w każdym systemie — trzeba tylko mnożyć przez jego podstawę.

---

## 2. Schemat Hornera

```text
wynik = 0
dla każdej cyfry c od lewej:
    wynik = wynik · p + wartość(c)
```

Dla `101101₂`:

| cyfra | obliczenie | wynik |
| :---: | --- | :---: |
| 1 | 0 · 2 + 1 | 1 |
| 0 | 1 · 2 + 0 | 2 |
| 1 | 2 · 2 + 1 | 5 |
| 1 | 5 · 2 + 1 | 11 |
| 0 | 11 · 2 + 0 | 22 |
| 1 | 22 · 2 + 1 | **45** |

Żadnych potęg — w każdym kroku jedno mnożenie i jedno dodawanie. Na kartce
to też najszybsza metoda.

```python
def na_dziesietny(napis, p):
    wynik = 0
    for c in napis:
        wynik = wynik * p + int(c)
    return wynik

print(na_dziesietny("101101", 2))
print(na_dziesietny("777", 8))
print(na_dziesietny("2027", 10))
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    45
    511
    2027
    ```

    Ta wersja działa tylko dla cyfr 0–9, bo `int("A")` to błąd. Poprawisz
    to w sekcji 4.

!!! example "Przewiduj"

    Policz schematem Hornera `1203₄`. Ile mnożeń wykonasz?

    ??? success "Przewiduj, potem sprawdź wynik"

        `1 → 1·4+2 = 6 → 6·4+0 = 24 → 24·4+3 = 99`. Wynik **99**, mnożenia
        **trzy** — o jedno mniej niż cyfr (pierwsze `0 · 4` można pominąć).

---

## 3. Z dziesiętnego na dowolny system

Odwracamy myśl z sekcji 1. Skoro dopisanie cyfry to „pomnóż przez `p`
i dodaj cyfrę”, to **ostatnia cyfra** liczby `n` w systemie `p` to reszta
z dzielenia `n % p`, a `n // p` to liczba bez tej cyfry. Powtarzamy, aż
zostanie zero:

| n | n // 2 | n % 2 — cyfra |
| :---: | :---: | :---: |
| 45 | 22 | 1 |
| 22 | 11 | 0 |
| 11 | 5 | 1 |
| 5 | 2 | 1 |
| 2 | 1 | 0 |
| 1 | 0 | 1 |

Reszty powstały **od ostatniej cyfry do pierwszej**, więc czytamy je od
dołu: `101101₂`. To ta sama para operacji `%` i `//`, którą w temacie „Od
problemu do programu” odcinałeś cyfry dziesiętne — tylko zamiast 10 jest `p`.

```python
def z_dziesietnego(n, p):
    napis = ""
    while n > 0:
        napis = str(n % p) + napis
        n = n // p
    return napis

print(z_dziesietnego(45, 2))
print(z_dziesietnego(2027, 8))
print(z_dziesietnego(0, 2))
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    101101
    3753

    ```

    Trzeci wiersz jest **pusty**: dla `n = 0` pętla nie wykona się ani razu.
    To przypadek brzegowy — liczba 0 powinna dać napis `"0"`. Dopisanie
    `str(n % p) + napis` (z przodu, a nie z tyłu) to sposób na czytanie
    reszt od dołu.

---

## 4. Cyfry powyżej 9 i zamiana p → q

W systemach o podstawie większej niż 10 cyfry o wartościach 10–15 zapisujemy
literami `A`–`F`. Najprostszy sposób na obie strony zamiany to napis ze
wszystkimi cyframi:

```python
CYFRY = "0123456789ABCDEF"
print(CYFRY[11])
print(CYFRY.index("E"))
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    B
    14
    ```

    `CYFRY[r]` daje znak cyfry o wartości `r`, a `CYFRY.index(c)` — wartość
    cyfry `c`. W funkcjach z sekcji 2 i 3 wystarczy zamienić `int(c)` na
    `CYFRY.index(c)` i `str(n % p)` na `CYFRY[n % p]`.

Zamiana z systemu `p` na system `q` to złożenie obu algorytmów: najpierw
na dziesiętny, potem na `q`. Dla `777₈ → ?₁₆`: Horner daje 511, dzielenie
przez 16 daje reszty 15, 15, 1, czyli `1FF₁₆`.

---

## 5. Skróty między systemami 2, 8 i 16

Gdy obie podstawy są potęgami dwójki, nie trzeba liczyć w dziesiętnym.
Jedna cyfra szesnastkowa to cztery bity, jedna ósemkowa — trzy:

```text
dwójkowy → szesnastkowy:   1 1111 1111₂   →   0001 1111 1111   →   1FF₁₆
dwójkowy → ósemkowy:       111 111 111₂   →   777₈
ósemkowy → szesnastkowy:   777₈ → 111 111 111₂ → 0001 1111 1111₂ → 1FF₁₆
```

Grupujesz **od prawej**, a brakujące bity w ostatniej grupie z lewej
uzupełniasz zerami. Zamiana ósemkowy ↔ szesnastkowy idzie przez dwójkowy —
nadal bez żadnego mnożenia.

---

## 6. Ułamki w systemie dwójkowym

Cyfry po przecinku mają wagi `1/2, 1/4, 1/8, …`, więc `0,101₂ = 1/2 + 1/8 =
0,625`. Zamiana w drugą stronę to **mnożenie przez 2**: część całkowita
wyniku jest kolejną cyfrą, część ułamkową mnożymy dalej.

| ułamek | · 2 | cyfra |
| :---: | :---: | :---: |
| 0,1 | 0,2 | 0 |
| 0,2 | 0,4 | 0 |
| 0,4 | 0,8 | 0 |
| 0,8 | 1,6 | 1 |
| 0,6 | 1,2 | 1 |
| 0,2 | 0,4 | 0 ← znów 0,2: od tego miejsca cyfry się powtarzają |

`0,1 = 0,0001100110011…₂` — **nieskończony ułamek okresowy**. Komputer
zapisuje skończoną liczbę cyfr, więc musi go uciąć. To jest właśnie źródło
wyniku `0.1 + 0.2 = 0.30000000000000004`, który znasz z tematu
o zaokrąglaniu liczb.

!!! example "Przewiduj"

    Które z tych ułamków mają skończony zapis dwójkowy: `0,5`, `0,75`, `0,2`, `0,375`?

    ??? success "Przewiduj, potem sprawdź wynik"

        `0,5 = 0,1₂`, `0,75 = 0,11₂`, `0,375 = 0,011₂` — skończone. `0,2`
        — nieskończony. Skończony zapis dwójkowy mają tylko ułamki, które da
        się zapisać z mianownikiem będącym potęgą dwójki: 3/8 tak, 1/5 nie.

!!! warning "Najczęstsze błędy"

    | Objaw | Przyczyna | Co zrobić |
    | --- | --- | --- |
    | `z_dziesietnego(6, 2)` daje `011` zamiast `110` | reszty dopisane na koniec napisu | dopisuj z przodu: `cyfra + napis` |
    | pusty wynik dla 0 | pętla `while n > 0` nie startuje | osobny warunek dla `n == 0` |
    | `ValueError: invalid literal for int()` | `int("A")` przy cyfrach szesnastkowych | `CYFRY.index(c)` |
    | `TypeError: can only concatenate str` | dopisujesz liczbę `n % p` do napisu | `CYFRY[n % p]` albo `str(n % p)` |
    | grupy bitów nie pasują | grupowanie od lewej | grupuj od prawej, z lewej dopisz zera |
    | wynik Hornera za duży | mnożenie przez 10 zamiast przez `p` | `wynik * p` |

---

## Ćwiczenia

Pobierz szkielet z gotowymi testami. Uzupełniasz pięć funkcji — dwie
ostatnie na ocenę wyższą — uruchamiasz plik i od razu widzisz, co
przechodzi. Minimum dla wszystkich: ćwiczenia 1–3.

[:material-language-python: Szkielet z testami (.py)](../pliki/zamiana-szkielet.py){ .md-button .md-button--primary download="zamiana-szkielet.py" }

W okienku niżej ten sam szkielet jest już wczytany: uzupełniasz funkcje,
a **▶ Uruchom** wykonuje cały plik razem z testami. Okienko pamięta twój kod
tylko w tej przeglądarce — na koniec lekcji zapisz go przyciskiem
**⤓ Zapisz .py**, bo plik przyda się do karty pracy.

<div class="py-konsola" data-plik="../../pliki/zamiana-szkielet.py" data-nazwa="zamiana.py"></div>

!!! note "Ćwiczenie 1. Na kartce, zanim usiądziesz do kodu"

    1. Schematem Hornera, w tabeli jak w sekcji 2: `110111₂`, `2120₃`, `3FA₁₆`.
    2. Dzieleniem z resztą, w tabeli jak w sekcji 3: 100 na system dwójkowy, 100 na trójkowy, 2027 na szesnastkowy.
    3. Przez grupowanie bitów: `1110101101₂` na ósemkowy i szesnastkowy, `5A₁₆` na ósemkowy.
    4. Mnożeniem przez 2 — pięć cyfr po przecinku: `0,3` i `0,6875`.

!!! note "Ćwiczenie 2. Schemat Hornera"

    Uzupełnij w szkielecie funkcję `na_dziesietny` (zadanie 1). Ma działać
    dla podstaw od 2 do 16, także z cyframi `A`–`F`. Wszystkie siedem testów
    ma przechodzić.

    ??? tip "Podpowiedź 1"

        Przepisz pętlę z sekcji 2 — zmienia się tylko sposób liczenia wartości cyfry.

    ??? tip "Podpowiedź 2"

        Wartość cyfry `c` to jej pozycja w napisie `CYFRY` — `CYFRY.index(c)`.

    ??? tip "Podpowiedź 3"

        `for c in napis:` → `wynik = wynik * p + CYFRY.index(c)`.

!!! note "Ćwiczenie 3. Dzielenie z resztą"

    Uzupełnij `z_dziesietnego` (zadanie 2). Pamiętaj o liczbie 0.

    ??? tip "Podpowiedź 1"

        Przepisz pętlę z sekcji 3. Czego w niej brakuje dla `n = 0` i dla cyfr powyżej 9?

    ??? tip "Podpowiedź 2"

        Na początku: `if n == 0: return "0"`. Cyfrę dopisuj z przodu: `CYFRY[n % p] + napis`.

    ??? tip "Podpowiedź 3"

        `while n > 0:` → `napis = CYFRY[n % p] + napis` → `n = n // p`.

!!! note "Ćwiczenie 4. Z dowolnego na dowolny (na ocenę dobrą)"

    Uzupełnij `zamien` (zadanie 3) — jednym wierszem, korzystając z dwóch
    poprzednich funkcji. W karcie pracy wyjaśnij, dlaczego test
    `zamien("10201", 3, 5)` daje `"400"`, rozpisując obie zamiany.

    ??? tip "Podpowiedź 1"

        Najpierw na dziesiętny, potem z dziesiętnego na `q`.

    ??? tip "Podpowiedź 2"

        Wynik jednej funkcji może być od razu argumentem drugiej.

    ??? tip "Podpowiedź 3"

        `return z_dziesietnego(na_dziesietny(napis, p), q)`

!!! note "Ćwiczenie 5. Grupowanie bitów (na ocenę bardzo dobrą)"

    Uzupełnij `dwojkowy_na_szesnastkowy` (zadanie 4) — **bez** liczenia
    wartości całej liczby. Wolno ci zamienić na liczbę jedną czwórkę bitów.

    ??? tip "Podpowiedź 1"

        Najpierw doprowadź długość napisu do wielokrotności 4. Jak sprawdzić, czy długość dzieli się przez 4?

    ??? tip "Podpowiedź 2"

        `while len(bity) % 4 != 0: bity = "0" + bity`. Potem pętla `for i in range(0, len(bity), 4)` — wycinek `bity[i:i + 4]` to jedna czwórka.

    ??? tip "Podpowiedź 3"

        Wartość czwórki policzy twoja `na_dziesietny(czworka, 2)`, a znak cyfry da `CYFRY[...]`. Dopisuj na koniec wyniku — tu kolejność jest od lewej.

!!! note "Ćwiczenie 6. Ułamki (na ocenę bardzo dobrą)"

    Uzupełnij `ulamek_dwojkowo` (zadanie 5). Ułamek jest podany jako
    licznik i mianownik liczb całkowitych — dzięki temu program nie
    popełnia błędów zaokrągleń, o których mówi sekcja 6.

    ??? tip "Podpowiedź 1"

        Mnożenie ułamka przez 2 to mnożenie licznika przez 2. Kiedy wynik jest większy lub równy 1?

    ??? tip "Podpowiedź 2"

        Wynik ≥ 1, gdy `licznik ≥ mianownik`. Wtedy cyfra to 1, a z ułamka zostaje `licznik - mianownik`.

    ??? tip "Podpowiedź 3"

        `for _ in range(k):` → `licznik = licznik * 2` → `if licznik >= mianownik:` dopisz `"1"` i odejmij mianownik, `else:` dopisz `"0"`.

## Sprawdź się

<div class="quiz" markdown="0">
<script type="application/json">
[
 {
  "pytanie": "Schemat Hornera dla 1101₂ daje kolejno wyniki pośrednie:",
  "opcje": ["1, 3, 6, 13", "1, 2, 4, 8", "1, 3, 7, 15", "8, 4, 0, 1"],
  "poprawna": 0,
  "wyjasnienie": "0·2+1 = 1, 1·2+1 = 3, 3·2+0 = 6, 6·2+1 = 13. Ciąg 8, 4, 0, 1 to wagi jedynek — inna metoda, która daje ten sam wynik."
 },
 {
  "pytanie": "Liczbę 13 dzielimy z resztą przez 2. Reszty kolejno to 1, 0, 1, 1. Jaki jest zapis dwójkowy 13?",
  "opcje": ["1011", "1101", "0111", "1110"],
  "poprawna": 1,
  "wyjasnienie": "Pierwsza reszta to ostatnia cyfra, więc reszty czytamy od końca: 1101₂ = 8 + 4 + 1 = 13. 1011 to reszty w kolejności powstawania — błąd, który daje 11."
 },
 {
  "pytanie": "Co wypisze: CYFRY = \"0123456789ABCDEF\"; print(CYFRY[12], CYFRY.index(\"9\"))?",
  "odpowiedz": ["C 9"],
  "wyjasnienie": "CYFRY[12] to znak o indeksie 12, czyli C. Indeks znaku 9 to 9 — dla cyfr 0–9 indeks równa się wartości."
 },
 {
  "pytanie": "Ile to jest 1F₁₆ w systemie ósemkowym?",
  "opcje": ["37", "31", "17", "77"],
  "poprawna": 0,
  "wyjasnienie": "1F₁₆ = 0001 1111₂ = 11 111₂ — po trzy bity od prawej: 011 111 = 37₈. 31 to wartość dziesiętna."
 },
 {
  "pytanie": "Funkcja z_dziesietnego(n, p) bez specjalnego przypadku dla zera zwraca dla n = 0:",
  "opcje": ["\"0\"", "pusty napis", "błąd dzielenia przez zero", "None"],
  "poprawna": 1,
  "wyjasnienie": "Warunek while n > 0 jest od razu fałszywy, więc napis zostaje pusty. Dzielenia przez zero tu nie ma — dzielimy przez p, a nie przez n."
 },
 {
  "pytanie": "Który ułamek ma skończony zapis w systemie dwójkowym?",
  "opcje": ["0,1", "0,2", "0,3", "0,625"],
  "poprawna": 3,
  "wyjasnienie": "0,625 = 5/8, a mianownik 8 to potęga dwójki: 0,101₂. Ułamki 0,1, 0,2 i 0,3 mają w mianowniku piątkę i w systemie dwójkowym są okresowe."
 },
 {
  "pytanie": "Ile to jest 2120₃ w systemie dziesiętnym?",
  "odpowiedz": ["69"],
  "wyjasnienie": "Horner: 2 → 2·3+1 = 7 → 7·3+2 = 23 → 23·3+0 = 69."
 },
 {
  "pytanie": "Dlaczego zamianę 2 → 16 można wykonać grupowaniem bitów, a 2 → 10 — nie?",
  "opcje": [
   "Bo 16 = 2⁴, więc każda cyfra szesnastkowa odpowiada dokładnie czterem bitom; 10 nie jest potęgą dwójki",
   "Bo system dziesiętny ma mniej cyfr",
   "Bo Python nie umie grupować dla podstawy 10",
   "Można — wystarczy grupować po trzy bity"
  ],
  "poprawna": 0,
  "wyjasnienie": "Grupowanie działa, gdy jedna podstawa jest potęgą drugiej. Trzy bity dają 8 wartości, cztery — 16, ale żadna liczba bitów nie daje dokładnie 10."
 }
]
</script>
</div>

## Karta pracy

Wypełnij kartę na tej stronie, a potem pobierz gotowy dokument Worda i oddaj
go przez **Zadania domowe w dzienniku VULCAN** — termin: najbliższa lekcja.
Do zrzutów ekranu wystarczy klawisz ++print-screen++ albo ++win+shift+s++.

<div class="kp-podsumowanie" data-karta="zamiana-systemow-liczbowych"></div>

<span id="karta" class="kp-kotwica"></span>

???+ karta "Rozwiń kartę pracy"

    <div class="karta-pracy" data-karta="zamiana-systemow-liczbowych"></div>

---

*Schemat nazwano od Williama George'a Hornera, który opisał go w 1819 r.
Przykłady i testy szkieletu uruchomiono w Pythonie 3 w grudniu 2026 r.*

Poprzedni temat: [Systemy liczbowe i reprezentacja danych](systemy-liczbowe.md) ·
następny: [Czy to jest palindrom?](palindromy.md)
