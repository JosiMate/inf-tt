# Szyfr Cezara i inne szyfry podstawieniowe

!!! abstract "O tym temacie"

    **3 godziny lekcyjne** · Dział VI. Algorytmika i programowanie w języku
    Python · podstawa programowa **I.2b, I.3, II.1**

    Szyfr Cezara szyfrowałeś już na kartce w temacie „Podstawy kryptografii”
    i widziałeś gotowy program, który go łamie. Teraz napiszesz go sam —
    i to tak, żeby działał dla dowolnego klucza, zostawiał spacje i znaki
    przestankowe na miejscu i dał się złamać jedną pętlą. Potem zbudujesz
    trzy kolejne szyfry podstawieniowe: Atbasz, szyfr z hasłem i szyfr
    Vigenère'a, który przez trzysta lat uchodził za niemożliwy do złamania.
    W każdym z nich pracuje ta sama para: **numer litery** i **reszta
    z dzielenia przez 26**.

    ??? abstract "Plan trzech lekcji"

        | Lekcja | Sekcje | Ćwiczenia |
        | :---: | --- | --- |
        | 1 | 1–3: litera jako liczba, szyfrowanie i odszyfrowanie Cezarem | 1–2 |
        | 2 | 4–5: atak siłowy, Atbasz, szyfr z hasłem, analiza częstości | 3–4 |
        | 3 | 6: szyfr Vigenère'a | 5 |

??? rozgrzewka "Na rozgrzewkę — 3 minuty, bez zaglądania"

    Odpowiedz w zeszycie, zanim zaczniesz nowy temat. Odpowiedzi rozwiń
    dopiero wtedy, gdy wszyscy skończą — nie liczą się do oceny.

    1. **Z poprzedniej lekcji.** Ile wynosi NWD(48, 18)? Podaj kolejne pary algorytmu z resztą.
    2. **Sprzed kilku tygodni.** Co wypisze `print("kajak"[-1], "kajak".index("j"))`?
    3. **Z dawniejszych tematów.** Zaszyfruj słowo `PIES` szyfrem Cezara z kluczem 3.

    ??? success "Odpowiedzi"

        1. `(48, 18) → (18, 12) → (12, 6) → (6, 0)`, NWD = 6.
        2. `k 2` — ostatni znak i indeks pierwszego wystąpienia `j`. Dziś metodą `index()` zamienisz literę na jej numer w alfabecie.
        3. `SLHV`. Dziś napiszesz program, który zrobi to dla każdego klucza.

!!! success "Kryteria sukcesu — sprawdź się na koniec tematu"

    Po tym temacie:

    1. Zamienię literę na jej numer w alfabecie i z powrotem, a przesunięcie „zawinę” resztą z dzielenia przez 26.
    2. Napiszę funkcję szyfrującą i odszyfrowującą szyfrem Cezara, która przepisuje bez zmian znaki spoza alfabetu.
    3. Złamię szyfr Cezara atakiem siłowym i wyjaśnię, dlaczego to możliwe.
    4. Zaszyfruję tekst Atbaszem i szyfrem z hasłem i porównam liczbę kluczy różnych szyfrów podstawieniowych.
    5. Wyjaśnię, jak analiza częstości łamie szyfry podstawieniowe i dlaczego szyfr Vigenère'a jest na nią odporniejszy.

!!! tip "Przykłady uruchomisz na tej stronie"

    Pod przykładami są okienka z Pythonem: zmień kod i kliknij **▶ Uruchom**
    (albo ++ctrl+enter++). **Zanim klikniesz, przewiduj** wynik — sprawdzisz
    go w ramce „Przewiduj, potem sprawdź wynik”. Pod ćwiczeniami są
    podpowiedzi; odsłaniaj je po kolei, dopiero gdy utkniesz.

---

## 1. Litera jako liczba

Używamy, jak w temacie o kryptografii, alfabetu łacińskiego: 26 wielkich
liter bez polskich znaków. Każda litera ma **numer** od 0 do 25:

| litera | A | B | C | … | K | … | X | Y | Z |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| numer | 0 | 1 | 2 | … | 10 | … | 23 | 24 | 25 |

W Pythonie najprościej trzymać alfabet w napisie: numer litery daje
`ALFABET.index(litera)`, a literę o numerze `i` — `ALFABET[i]`. (Można też
użyć `ord(litera) - 65`, bo `A` ma w ASCII numer 65 — sposób z napisem
łatwiej jednak przerobić na inny alfabet.)

Szyfr Cezara to **dodanie klucza do numeru**. Gdy wynik przekroczy 25,
trzeba wrócić na początek alfabetu — i to jest dokładnie reszta z dzielenia
przez 26.

```python
ALFABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
print(ALFABET.index("K"), ALFABET[(10 + 3) % 26])
print((23 + 3) % 26, ALFABET[(23 + 3) % 26])
print(-3 % 26)
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    10 N
    0 A
    23
    ```

    `X` (23) z kluczem 3 daje 26, a `26 % 26 = 0` — litera `A`. Ostatni
    wiersz jest ważny przy odszyfrowaniu: w Pythonie reszta z dzielenia
    przez 26 jest **zawsze od 0 do 25**, także dla liczb ujemnych.

---

## 2. Szyfrowanie

Algorytm dla całego tekstu:

1. Zamień tekst na wielkie litery.
2. Dla każdego znaku: jeżeli jest w alfabecie — zamień go na
   `ALFABET[(numer + k) % 26]`; jeżeli nie (spacja, cyfra, przecinek,
   polska litera) — przepisz bez zmian.

!!! example "Przewiduj"

    Zaszyfruj kluczem 3 tekst `Ala ma kota!`, a kluczem 13 słowo `HELLO`.

    ??? success "Przewiduj, potem sprawdź wynik"

        `DOD PD NRWD!` i `URYYB`. Klucz 13 to **ROT13** — szyfruje
        i odszyfrowuje tym samym przesunięciem, bo 13 + 13 = 26.

---

## 3. Odszyfrowanie

Odszyfrowanie to przesunięcie **wstecz**: klucz `−k`. Dzięki temu, że
`%` w Pythonie zawsze daje wynik od 0 do 25, nie trzeba osobnego
przypadku — wystarczy wywołać funkcję szyfrującą z kluczem `−k`. To samo
da klucz `26 − k`.

| klucz szyfrowania | klucz odszyfrowania | równoważny |
| :---: | :---: | :---: |
| 3 | −3 | 23 |
| 13 | −13 | 13 |
| 29 | −29 | 23 (bo 29 to obrót o 26 i jeszcze 3) |

---

## 4. Atak siłowy

Szyfr Cezara ma tylko 26 kluczy (w tym bezużyteczny klucz 0). Komputer
sprawdzi je wszystkie w ułamku sekundy — a człowiek od razu zobaczy, który
wynik jest polskim tekstem:

```python
ALFABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def cezar(tekst, k):
    wynik = ""
    for znak in tekst.upper():
        if znak in ALFABET:
            wynik = wynik + ALFABET[(ALFABET.index(znak) + k) % 26]
        else:
            wynik = wynik + znak
    return wynik

szyfr = "WTSOS AMIGDSVIQ"
for k in range(1, 6):
    print(k, cezar(szyfr, -k))
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    1 VSRNR ZLHFCRUHP
    2 URQMQ YKGEBQTGO
    3 TQPLP XJFDAPSFN
    4 SPOKO WIECZOREM
    5 RONJN VHDBYNQDL
    ```

Gdy wiadomo, jakie słowo jest w wiadomości (na przykład podpis albo
powitanie), komputer sam wskaże klucz: wystarczy sprawdzać, czy
odszyfrowany tekst **zawiera** to słowo — operator `in`.

---

## 5. Inne szyfry podstawieniowe

Cezar to szczególny przypadek **szyfru podstawieniowego**: każda litera
zawsze zamienia się w tę samą literę. Zamiast przesunięcia można użyć
dowolnej tabeli zamian — **alfabetu szyfru**.

| szyfr | jak powstaje alfabet szyfru | liczba kluczy |
| --- | --- | ---: |
| Cezar | przesunięcie o `k` | 26 |
| Atbasz | alfabet odwrócony: A↔Z, B↔Y, … (numer `i` → `25 − i`) | 1 |
| z hasłem | najpierw litery hasła bez powtórzeń, potem reszta alfabetu | tyle, ile haseł |
| dowolne podstawienie | każda permutacja alfabetu | 26! ≈ 4 · 10²⁶ |

Szyfr z hasłem `KLUCZ`:

```text
ALFABET:  A B C D E F G H I J K L M N O P Q R S T U V W X Y Z
SZYFR:    K L U C Z A B D E F G H I J M N O P Q R S T V W X Y
```

`TAJNE` → `RKFJZ`.

Kluczy dowolnego podstawienia jest tyle, że atak siłowy nie wchodzi
w grę. A jednak wszystkie te szyfry łamie się łatwo — **analizą
częstości**. W każdym języku niektóre litery są częstsze od innych,
a szyfr podstawieniowy tylko zmienia ich nazwy, nie liczbę. Najczęstsza
litera szyfrogramu odpowiada najpewniej jednej z najczęstszych liter
języka.

```python
tekst = "ALA MA KOTA A KOT MA ALE"
for litera in "AKLMOT":
    print(litera, tekst.count(litera))
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    A 7
    K 2
    L 2
    M 2
    O 2
    T 2
    ```

    Po zaszyfrowaniu dowolnym podstawieniem w szyfrogramie też będzie
    litera, która występuje 7 razy — i to ona zdradzi `A`.

---

## 6. Szyfr Vigenère'a

Pomysł na obronę przed analizą częstości: **zmieniać klucz przy każdej
literze**. W szyfrze Vigenère'a (opisanym w XVI w.) kluczem jest hasło —
każda kolejna litera tekstu jest przesuwana Cezarem o numer kolejnej
litery hasła, a hasło powtarza się w kółko.

```text
tekst:     A T A K   O   S W I C I E
hasło:     L E W L   E   W L E W L E      (L = 11, E = 4, W = 22)
szyfr:     L X W V   S   O H M Y T I
```

Ta sama litera `A` zamieniła się raz w `L`, raz w `W` — liczenie częstości
pojedynczych liter nic nie daje. Szyfr nazywano „nie do złamania”, dopóki
w XIX w. nie pokazano, jak najpierw odgadnąć **długość hasła**, a potem
złamać go jak kilka osobnych Cezarów. Znaki spoza alfabetu (spacje) nie
zużywają liter hasła.

!!! example "Przewiduj"

    Co da szyfr Vigenère'a dla tekstu `AAAAAA` i hasła `LEW`?

    ??? success "Przewiduj, potem sprawdź wynik"

        `LEWLEW` — przesunięcie litery `A` (numer 0) daje literę klucza.
        Długi ciąg powtórzeń w tekście jawnym zdradza więc hasło — jedna
        z dróg do złamania szyfru.

!!! warning "Najczęstsze błędy"

    | Objaw | Przyczyna | Co zrobić |
    | --- | --- | --- |
    | `IndexError` przy `X`, `Y`, `Z` | brak zawinięcia: numer + k > 25 | `% 26` |
    | `ValueError: substring not found` | `ALFABET.index(" ")` — spacji nie ma w alfabecie | najpierw `if znak in ALFABET:` |
    | spacje i przecinki znikają | znaki spoza alfabetu pominięte | w `else` przepisz znak bez zmian |
    | małe litery zostają bez zmian | `"a"` nie występuje w `ALFABET` | `tekst.upper()` na początku |
    | odszyfrowany tekst „przesunięty dwa razy” | odszyfrowanie z kluczem `+k` | klucz `−k` |
    | Vigenère przesunięty po spacji | spacja zużyła literę hasła | licznik liter hasła zwiększaj tylko przy literach |

---

## Ćwiczenia

Pobierz szkielet z gotowymi testami. Uzupełniasz sześć funkcji — dwie
ostatnie na ocenę wyższą. Minimum dla wszystkich: ćwiczenia 1–3.

[:material-language-python: Szkielet z testami (.py)](../pliki/cezar-szkielet.py){ .md-button .md-button--primary download="cezar-szkielet.py" }

W okienku niżej ten sam szkielet jest już wczytany: uzupełniasz funkcje,
a **▶ Uruchom** wykonuje cały plik razem z testami. Okienko pamięta twój kod
tylko w tej przeglądarce — na koniec lekcji zapisz go przyciskiem
**⤓ Zapisz .py**.

<div class="py-konsola" data-plik="../../pliki/cezar-szkielet.py" data-nazwa="cezar.py"></div>

!!! note "Ćwiczenie 1. Na kartce"

    1. Zaszyfruj Cezarem z kluczem 5 tekst `SZYFR ZAWIJA SIE`.
    2. Odszyfruj `VCLPG UBMQNC`, wiedząc, że klucz jest mniejszy od 5.
    3. Zaszyfruj Atbaszem słowo `KOT` i zaszyfruj wynik jeszcze raz. Co zauważasz?
    4. Zapisz alfabet szyfru z hasłem `INFORMATYKA` i zaszyfruj nim słowo `SZKOLA`.

!!! note "Ćwiczenie 2. Szyfr Cezara"

    Uzupełnij `cezar` (zadanie 1). Funkcja ma działać dla każdego klucza —
    także 29 i −1 — i przepisywać bez zmian znaki spoza alfabetu.

    ??? tip "Podpowiedź 1"

        Pętla po znakach `tekst.upper()`. Dla każdego znaku jedna decyzja: czy jest w alfabecie?

    ??? tip "Podpowiedź 2"

        `if znak in ALFABET:` → nowa litera `ALFABET[(ALFABET.index(znak) + k) % 26]`; `else:` → sam znak.

    ??? tip "Podpowiedź 3"

        Kod z sekcji 4 jest gotową funkcją — przepisz go i zrozum każdy wiersz, bo w zadaniach 3 i 4 zmieni się tylko wzór na nową literę.

!!! note "Ćwiczenie 3. Odszyfrowanie i atak siłowy"

    Uzupełnij `odszyfruj_cezar` (jednym wierszem) i `zlam_cezar`
    (zadanie 2). Potem złam w osobnym okienku szyfrogram
    `ZNETUREVGN TBGBJR` bez wskazówki — wypisz wszystkie 26 możliwości
    i wybierz właściwą.

    ??? tip "Podpowiedź 1"

        Odszyfrowanie to szyfrowanie z kluczem przeciwnym. Łamanie: pętla po wszystkich kluczach.

    ??? tip "Podpowiedź 2"

        `return cezar(szyfrogram, -k)`. W `zlam_cezar`: `for k in range(26):` i warunek z operatorem `in`.

    ??? tip "Podpowiedź 3"

        `if slowo.upper() in odszyfruj_cezar(szyfrogram, k): return k` — a po pętli `return None`.

!!! note "Ćwiczenie 4. Atbasz i szyfr z hasłem (na ocenę dobrą)"

    Uzupełnij `atbash` (zadanie 3), `alfabet_z_hasla` i `podstaw`
    (zadanie 4). W karcie pracy wyjaśnij, dlaczego Atbasz nie potrzebuje
    osobnej funkcji do odszyfrowania.

    ??? tip "Podpowiedź 1"

        `atbash` i `podstaw` to kopie funkcji `cezar` — zmienia się tylko wzór na nową literę.

    ??? tip "Podpowiedź 2"

        Atbasz: `ALFABET[25 - ALFABET.index(znak)]`. Podstawienie: `alfabet_szyfru[ALFABET.index(znak)]`.

    ??? tip "Podpowiedź 3"

        `alfabet_z_hasla`: przejdź po znakach napisu `haslo.upper() + ALFABET` i dopisuj znak, gdy `znak in ALFABET and znak not in wynik`.

!!! note "Ćwiczenie 5. Szyfr Vigenère'a (na ocenę bardzo dobrą)"

    Uzupełnij `vigenere` (zadanie 5). Potem dopisz w osobnym okienku
    funkcję odszyfrowującą i sprawdź ją na tekście z sekcji 6.

    ??? tip "Podpowiedź 1"

        Potrzebny jest osobny licznik liter hasła `j`, który rośnie tylko przy literach tekstu.

    ??? tip "Podpowiedź 2"

        Litera hasła dla `j`-tej litery tekstu: `haslo[j % len(haslo)]`, a jej numer to przesunięcie.

    ??? tip "Podpowiedź 3"

        W pętli: `if znak in ALFABET:` → `k = ALFABET.index(haslo[j % len(haslo)].upper())`, nowa litera jak w Cezarze, `j += 1`; `else:` przepisz znak.

## Sprawdź się

<div class="quiz" markdown="0">
<script type="application/json">
[
 {
  "pytanie": "Zaszyfruj szyfrem Cezara z kluczem 3 słowo XYZ.",
  "odpowiedz": ["ABC"],
  "wyjasnienie": "X ma numer 23, (23 + 3) % 26 = 0 — litera A. Tak samo Y → B, Z → C."
 },
 {
  "pytanie": "Co wypisze print(-5 % 26)?",
  "opcje": ["-5", "5", "21", "Błąd"],
  "poprawna": 2,
  "wyjasnienie": "W Pythonie reszta z dzielenia przez dodatnią liczbę jest zawsze nieujemna: −5 = −1 · 26 + 21. Dlatego odszyfrowanie kluczem −k działa bez dodatkowych warunków."
 },
 {
  "pytanie": "Funkcja wywołuje ALFABET.index(znak) dla każdego znaku tekstu „ALA MA KOTA”. Co się stanie?",
  "opcje": [
   "Zaszyfruje cały tekst",
   "ValueError przy spacji, bo spacji nie ma w alfabecie",
   "Pominie spacje",
   "Zamieni spacje na A"
  ],
  "poprawna": 1,
  "wyjasnienie": "index() zgłasza błąd, gdy szukanego znaku nie ma w napisie. Najpierw trzeba sprawdzić if znak in ALFABET."
 },
 {
  "pytanie": "Ile prób musi wykonać atak siłowy na szyfr Cezara w alfabecie 26-literowym?",
  "opcje": ["26 albo mniej", "26!", "2²⁶", "Nieskończenie wiele"],
  "poprawna": 0,
  "wyjasnienie": "Różnych kluczy jest tylko 26 (klucz 27 działa tak samo jak 1). 26! to liczba kluczy dowolnego podstawienia."
 },
 {
  "pytanie": "Dlaczego ROT13 szyfruje i odszyfrowuje tą samą operacją?",
  "opcje": [
   "Bo 13 jest liczbą pierwszą",
   "Bo dwukrotne przesunięcie o 13 to przesunięcie o 26, czyli powrót do tej samej litery",
   "Bo pomija samogłoski",
   "Bo działa tylko na wielkich literach"
  ],
  "poprawna": 1,
  "wyjasnienie": "13 + 13 = 26, a 26 % 26 = 0. To, że 13 jest pierwsza, nie ma znaczenia — dla klucza 11 to by nie zadziałało."
 },
 {
  "pytanie": "Jak zaszyfruje się słowo KOT szyfrem Atbasz?",
  "odpowiedz": ["PLG"],
  "wyjasnienie": "K (10) → 25 − 10 = 15 = P, O (14) → 11 = L, T (19) → 6 = G."
 },
 {
  "pytanie": "Dlaczego dowolny szyfr podstawieniowy, choć ma 26! kluczy, łatwo złamać?",
  "opcje": [
   "Bo komputer sprawdzi 26! kluczy w sekundę",
   "Bo każda litera zawsze zamienia się w tę samą, więc częstość liter w szyfrogramie zdradza, która jest która",
   "Bo klucz jest zawsze zapisany w szyfrogramie",
   "Nie da się go złamać"
  ],
  "poprawna": 1,
  "wyjasnienie": "26! ≈ 4 · 10²⁶ to za dużo na atak siłowy. Analiza częstości omija ten problem: nie szuka klucza, tylko dopasowuje najczęstsze litery szyfrogramu do najczęstszych liter języka."
 },
 {
  "pytanie": "Co odróżnia szyfr Vigenère'a od szyfru Cezara?",
  "opcje": [
   "Używa innego alfabetu",
   "Przesunięcie zmienia się od litery do litery według hasła, więc ta sama litera może dać różne litery szyfrogramu",
   "Zmienia kolejność liter, a nie same litery",
   "Nie da się go odszyfrować"
  ],
  "poprawna": 1,
  "wyjasnienie": "W tekście ATAK O SWICIE z hasłem LEW pierwsze A zamieniło się w L, a drugie w W. Zmianę kolejności liter robią szyfry przestawieniowe, a nie podstawieniowe."
 }
]
</script>
</div>

## Karta pracy

Wypełnij kartę na tej stronie, a potem pobierz gotowy dokument Worda i oddaj
go przez **Zadania domowe w dzienniku VULCAN** — termin: najbliższa lekcja.
Do zrzutów ekranu wystarczy klawisz ++print-screen++ albo ++win+shift+s++.

<div class="kp-podsumowanie" data-karta="szyfr-cezara"></div>

<span id="karta" class="kp-kotwica"></span>

???+ karta "Rozwiń kartę pracy"

    <div class="karta-pracy" data-karta="szyfr-cezara"></div>

---

*Szyfr Vigenère'a opisał Giovan Battista Bellaso w 1553 r. — nazwę dostał
od Blaise'a de Vigenère'a, który opublikował podobny szyfr później. Ogólną
metodę łamania podał Friedrich Kasiski w 1863 r. Przykłady i testy
szkieletu uruchomiono w Pythonie 3 w grudniu 2026 r.*

Poprzedni temat: [Algorytm Euklidesa i działania na ułamkach](algorytm-euklidesa.md) ·
podsumowanie działu: [Wiesz, umiesz, zdasz](wiesz-umiesz-zdasz-6.md).
