# Działania na liczbach w systemach innych niż dziesiętny

!!! abstract "O tym temacie"

    **3 godziny lekcyjne** · Dział VI. Algorytmika i programowanie w języku
    Python · podstawa programowa **I.2a, I.3, II.1, II.3**

    Procesor nie zamienia liczb na dziesiętne, żeby je dodać — liczy wprost
    w systemie dwójkowym, tym samym sposobem, którym ty dodajesz pisemnie
    w zeszycie. W tym temacie policzysz pisemnie w systemach dwójkowym,
    ósemkowym i szesnastkowym, zobaczysz, że mnożenie dwójkowe to tylko
    przesuwanie i dodawanie, i dowiesz się, co się dzieje, gdy wynik nie
    mieści się w ośmiu bitach. Na koniec poznasz **kod U2** — sposób, w jaki
    komputer zapisuje liczby ujemne.

    ??? abstract "Plan trzech lekcji"

        | Lekcja | Sekcje | Ćwiczenia |
        | :---: | --- | --- |
        | 1 | 1–2: dodawanie i odejmowanie pisemne w dowolnym systemie | 1–3 |
        | 2 | 3–4: mnożenie dwójkowe, przesunięcia bitowe, przepełnienie | 4 |
        | 3 | 5: liczby ujemne w kodzie U2 | 5 |

??? rozgrzewka "Na rozgrzewkę — 3 minuty, bez zaglądania"

    Odpowiedz w zeszycie, zanim zaczniesz nowy temat. Odpowiedzi rozwiń
    dopiero wtedy, gdy wszyscy skończą — nie liczą się do oceny.

    1. **Z poprzedniej lekcji.** Ile dzieleń wykona funkcja sprawdzająca do pierwiastka dla `n = 25` i co zwróci?
    2. **Sprzed kilku tygodni.** Zamień `1011₂` na dziesiętny schematem Hornera.
    3. **Z dawniejszych tematów.** Jaki jest adres rozgłoszeniowy sieci `192.168.1.0/24`?

    ??? success "Odpowiedzi"

        1. Cztery (`d = 2, 3, 4, 5`) i zwróci „nie jest pierwsza” — piątka dzieli 25.
        2. `1 → 2 → 5 → 11`, czyli 11.
        3. `192.168.1.255` — w ostatnim bajcie same jedynki (`11111111₂`). Dodaj do niego jedynkę na ośmiu bitach — dziś zobaczysz, co wyjdzie.

!!! success "Kryteria sukcesu — sprawdź się na koniec tematu"

    Po tym temacie:

    1. Dodam i odejmę pisemnie dwie liczby w systemie dwójkowym, ósemkowym i szesnastkowym, pilnując przeniesień i pożyczek.
    2. Pomnożę dwie liczby dwójkowe przesunięciami i dodawaniem i wyjaśnię, co robi przesunięcie bitowe w lewo i w prawo.
    3. Rozpoznam przepełnienie przy ograniczonej liczbie bitów i policzę wynik, jaki zapisze komputer.
    4. Zapiszę liczbę ujemną w kodzie U2 i odczytam wartość liczby zapisanej w U2.
    5. Napiszę funkcje liczące pisemnie na napisach cyfr, bez zamiany na system dziesiętny.

!!! tip "Przykłady uruchomisz na tej stronie"

    Pod przykładami są okienka z Pythonem: zmień kod i kliknij **▶ Uruchom**
    (albo ++ctrl+enter++). **Zanim klikniesz, przewiduj** wynik — sprawdzisz
    go w ramce „Przewiduj, potem sprawdź wynik”. Pod ćwiczeniami są
    podpowiedzi; odsłaniaj je po kolei, dopiero gdy utkniesz.

---

## 1. Dodawanie pisemne w dowolnym systemie

Dodając pisemnie w systemie dziesiętnym, przenosisz jedynkę, gdy suma
cyfr osiąga 10. W systemie o podstawie `p` przenosisz, gdy suma osiąga
`p`: **cyfra wyniku to `suma % p`, przeniesienie to `suma // p`**.

W systemie dwójkowym cała tabliczka dodawania mieści się w czterech
wierszach:

| | wynik | cyfra | przeniesienie |
| --- | :---: | :---: | :---: |
| 0 + 0 | 0 | 0 | 0 |
| 0 + 1 | 1 | 1 | 0 |
| 1 + 1 | 10₂ | 0 | 1 |
| 1 + 1 + 1 (z przeniesieniem) | 11₂ | 1 | 1 |

```text
przeniesienia:  1 1 1 1
                  1 0 1 1      (11)
              +     1 1 1      ( 7)
              -----------
                1 0 0 1 0      (18)
```

W systemie szesnastkowym tak samo, tylko przeniesienie pojawia się przy 16:
`B + F = 11 + 15 = 26 = 1 · 16 + 10`, więc cyfra `A`, przeniesienie 1.

```python
print(bin(0b1011 + 0b111))
print(hex(0x7EB + 0x1F))
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    0b10010
    0x80a
    ```

    Python sprawdza wynik, ale liczy po swojemu. W ćwiczeniach napiszesz
    funkcję, która liczy **pisemnie**, cyfra po cyfrze — tak jak procesor.

---

## 2. Odejmowanie pisemne

Gdy cyfra odjemnika jest większa, **pożyczasz** jedną jednostkę
z następnej pozycji — a ona jest warta `p`, nie 10. W systemie dwójkowym
pożyczona jedynka to `10₂ = 2`.

```text
                  1 0 0 1 0      (18)
              -     1 1 1        ( 7)
              -----------
                    1 0 1 1      (11)
```

Od prawej: `0 − 1` — pożyczka, `2 − 1 = 1`; `1 − 1 − 1` (pożyczka) — znów
pożyczka, `2 + 1 − 1 − 1 = 1`; `0 − 1 − 1` — pożyczka, `2 − 2 = 0`;
`0 − 0 − 1` — pożyczka, `2 − 1 = 1`; `1 − 0 − 1 = 0`. Wynik `01011₂ = 1011₂`.

!!! example "Przewiduj"

    Ile to jest `100₁₆ − 1₁₆`? A `1000₈ − 1₈`?

    ??? success "Przewiduj, potem sprawdź wynik"

        `FF₁₆` i `777₈` — jak `1000 − 1 = 999` w dziesiętnym: wszystkie
        cyfry stają się największą cyfrą systemu.

---

## 3. Mnożenie dwójkowe i przesunięcia

Tabliczka mnożenia dwójkowego jest najprostsza na świecie: `0 · 0 = 0 · 1 =
1 · 0 = 0`, `1 · 1 = 1`. Mnożenie pisemne sprowadza się więc do
**przepisania mnożnej albo zer** i dodania wierszy:

```text
                    1 0 1 1      (11)
              ×       1 0 1      ( 5)
              -------------
                    1 0 1 1      ← jedynka: przepisz
                  0 0 0 0        ← zero: same zera
              + 1 0 1 1          ← jedynka: przepisz, przesunięte o 2
              -------------
                1 1 0 1 1 1      (55)
```

Dopisanie zera z prawej to w systemie dwójkowym **mnożenie przez 2**
(w dziesiętnym — przez 10). Procesor robi to jedną instrukcją:
**przesunięciem bitowym w lewo**. Przesunięcie w prawo odcina ostatni bit,
czyli dzieli całkowicie przez 2.

```python
print(0b1011 << 2, 0b1011 >> 1)
print(bin(0b1011 << 2))
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    44 5
    0b101100
    ```

    `11 << 2` to `11 · 2 · 2 = 44` (dopisane dwa zera), `11 >> 1` to
    `11 // 2 = 5` (odcięty ostatni bit).

---

## 4. Przepełnienie

W Pythonie liczby całkowite mogą być dowolnie duże. W procesorze
i w większości języków programowania liczba ma **stałą liczbę bitów** —
na przykład 8. Gdy wynik się nie mieści, przeniesienie z najstarszej
pozycji po prostu **znika**. To jest **przepełnienie** (ang. *overflow*).

```text
     11001000     (200)
   + 01100100     (100)
   ----------
   1 00101100     (300 — ale dziewiąty bit się nie mieści)
     00101100     (44 — tyle zapisze 8-bitowy rejestr)
```

Odcięcie bitów powyżej ósmego to to samo, co reszta z dzielenia przez
`2⁸ = 256`:

```python
a, b = 200, 100
print(a + b, (a + b) % 256)
print((255 + 1) % 256)
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    300 44
    0
    ```

    `255 + 1` na ośmiu bitach daje 0 — jak licznik kilometrów, który po
    `999999` pokazuje `000000`. To odpowiedź na pytanie z rozgrzewki.

---

## 5. Liczby ujemne — kod U2

Jak zapisać `−5` samymi zerami i jedynkami? Najczęściej używany sposób to
**kod uzupełnień do dwóch (U2)**. Pomysł jest jeden: **najstarszy bit ma
wagę ujemną**. Na ośmiu bitach wagi to:

| waga | **−128** | 64 | 32 | 16 | 8 | 4 | 2 | 1 |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `11111011` | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 |

`−128 + 64 + 32 + 16 + 8 + 2 + 1 = −5`. Najstarszy bit mówi od razu
o znaku: `1` — liczba ujemna, `0` — nieujemna. Zakres na ośmiu bitach to
od **−128 do 127**.

Przepis na zapis liczby ujemnej `−x`:

1. zapisz `x` dwójkowo na wszystkich bitach: `5 = 00000101`;
2. odwróć każdy bit: `11111010`;
3. dodaj 1: `11111011`.

To samo daje wzór: `−x` w U2 na `n` bitach to zapis dwójkowy liczby
`2ⁿ − x` (tu `256 − 5 = 251`).

Największa zaleta U2: **odejmowanie to dodawanie liczby przeciwnej**,
a przeniesienie poza ósmy bit się pomija — dokładnie jak przy
przepełnieniu. Procesor nie potrzebuje osobnego układu do odejmowania.

```text
     00000111     (7)
   + 11111011     (−5)
   ----------
   1 00000010     → odrzucamy przeniesienie → 2
```

```python
print(format(256 - 5, "b"))
print(format((7 + 251) % 256, "08b"))
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    11111011
    00000010
    ```

    `"08b"` znaczy: dwójkowo, na co najmniej 8 znakach, z zerami
    z przodu.

!!! example "Przewiduj"

    Jaką wartość ma w U2 ośmiobitowy zapis `10000000`? A `11111111`?

    ??? success "Przewiduj, potem sprawdź wynik"

        `10000000 = −128` (tylko waga ujemna), `11111111 = −128 + 127 = −1`.

!!! warning "Najczęstsze błędy"

    | Objaw | Przyczyna | Co zrobić |
    | --- | --- | --- |
    | `1 + 1 = 2` w systemie dwójkowym | cyfra 2 nie istnieje | `1 + 1 = 10₂`: cyfra 0, przeniesienie 1 |
    | przeniesienie przy 10 w systemie szesnastkowym | dziesiętny nawyk | przenosisz, gdy suma ≥ `p` |
    | pożyczka warta 10 | jw. | pożyczona jednostka jest warta `p` |
    | wynik zaczyna się od zer | po odejmowaniu zostały zera z przodu | usuń zera wiodące, zero zapisz jako `0` |
    | zgubiona ostatnia cyfra wyniku dodawania | przeniesienie z najstarszej pozycji nie zostało dopisane | po pętli dopisz przeniesienie |
    | `−5` w U2 to `10000101` | najstarszy bit potraktowany jak sam znak | odwróć bity i dodaj 1 |
    | U2 zapis ma mniej niż 8 bitów | brak zer wiodących dla liczb dodatnich | uzupełnij zerami z lewej |

---

## Ćwiczenia

Pobierz szkielet z gotowymi testami. Funkcje działają na **napisach cyfr**
— liczysz pisemnie, bez zamiany całych liczb na dziesiętne. Minimum dla
wszystkich: ćwiczenia 1–3.

[:material-language-python: Szkielet z testami (.py)](../pliki/dzialania-szkielet.py){ .md-button .md-button--primary download="dzialania-szkielet.py" }

W okienku niżej ten sam szkielet jest już wczytany: uzupełniasz funkcje,
a **▶ Uruchom** wykonuje cały plik razem z testami. Okienko pamięta twój kod
tylko w tej przeglądarce — na koniec lekcji zapisz go przyciskiem
**⤓ Zapisz .py**.

<div class="py-konsola" data-plik="../../pliki/dzialania-szkielet.py" data-nazwa="dzialania.py"></div>

!!! note "Ćwiczenie 1. Na kartce"

    Policz pisemnie, zapisując przeniesienia i pożyczki. Każdy wynik sprawdź,
    zamieniając liczby na dziesiętne.

    1. `10110₂ + 1101₂`, `11001₂ − 1011₂`, `1101₂ · 110₂`
    2. `A9₁₆ + 5C₁₆`, `765₈ + 37₈`
    3. Na ośmiu bitach: `11110000₂ + 00100000₂` — jaki wynik zapisze rejestr?
    4. Zapisz w U2 na ośmiu bitach: `−100`, `−37`, `127`. Odczytaj: `10011100`, `11011011`.

!!! note "Ćwiczenie 2. Dodawanie pisemne"

    Uzupełnij `dodaj` (zadanie 1). Działa dla każdej podstawy od 2 do 16.

    ??? tip "Podpowiedź 1"

        Najpierw wyrównaj długości obu napisów — krótszy uzupełnij zerami z lewej. Wtedy cyfry o tym samym indeksie stoją w jednej kolumnie.

    ??? tip "Podpowiedź 2"

        `d = max(len(a), len(b))`, `a = a.rjust(d, "0")`. Pętla od prawej: `for i in range(d - 1, -1, -1):`. Wartość cyfry: `CYFRY.index(a[i])`.

    ??? tip "Podpowiedź 3"

        W pętli: `suma = CYFRY.index(a[i]) + CYFRY.index(b[i]) + przen`, `wynik = CYFRY[suma % p] + wynik`, `przen = suma // p`. Po pętli: `if przen > 0: wynik = CYFRY[przen] + wynik`.

!!! note "Ćwiczenie 3. Odejmowanie pisemne"

    Uzupełnij `odejmij` (zadanie 2). Na końcu użyj gotowej funkcji
    `bez_zer_wiodacych`.

    ??? tip "Podpowiedź 1"

        Szkielet pętli jest taki sam jak w dodawaniu. Zmienia się tylko to, co liczysz w każdej kolumnie.

    ??? tip "Podpowiedź 2"

        `roznica = CYFRY.index(a[i]) - CYFRY.index(b[i]) - pozyczka`. Gdy wyjdzie ujemna — pożyczasz `p`.

    ??? tip "Podpowiedź 3"

        `if roznica < 0: roznica = roznica + p; pozyczka = 1` `else: pozyczka = 0`, potem `wynik = CYFRY[roznica] + wynik`. Na końcu `return bez_zer_wiodacych(wynik)`.

!!! note "Ćwiczenie 4. Mnożenie dwójkowe (na ocenę dobrą)"

    Uzupełnij `pomnoz_dwojkowo` (zadanie 3), korzystając z funkcji `dodaj`.
    W karcie pracy wyjaśnij, dlaczego dopisanie zera mnoży liczbę dwójkową
    przez 2.

    ??? tip "Podpowiedź 1"

        Przejdź po cyfrach `b` od prawej. Przy każdej jedynce do wyniku dodajesz `a` z odpowiednią liczbą zer na końcu.

    ??? tip "Podpowiedź 2"

        Pozycja `k` liczona od prawej to `b[len(b) - 1 - k]`. Przesunięta mnożna: `a + "0" * k`.

    ??? tip "Podpowiedź 3"

        `for k in range(len(b)):` → `if b[len(b) - 1 - k] == "1": wynik = dodaj(wynik, a + "0" * k, 2)`.

!!! note "Ćwiczenie 5. Kod U2 (na ocenę bardzo dobrą)"

    Uzupełnij `na_u2` i `z_u2` (zadanie 4). Potem w osobnym okienku sprawdź
    na kilku parach, że `z_u2(na_u2(x, 8)) == x` dla każdego `x` od −128
    do 127 — jedną pętlą.

    ??? tip "Podpowiedź 1"

        `na_u2`: najpierw sprawdź zakres. Liczbę ujemną zamień na `2 ** bity + n` — wtedy zostaje zwykły zapis dwójkowy.

    ??? tip "Podpowiedź 2"

        Zapis z zerami: `format(n, "b").rjust(bity, "0")`. W `z_u2` najstarszy bit to `napis[0]` z wagą `-2 ** (len(napis) - 1)`.

    ??? tip "Podpowiedź 3"

        `z_u2`: `wartosc = -int(napis[0]) * 2 ** (len(napis) - 1)`, potem dla `i` od 1 dodaj `int(napis[i]) * 2 ** (len(napis) - 1 - i)`.

## Sprawdź się

<div class="quiz" markdown="0">
<script type="application/json">
[
 {
  "pytanie": "Ile to jest 1 + 1 + 1 w systemie dwójkowym?",
  "opcje": ["3", "11", "10", "111"],
  "poprawna": 1,
  "wyjasnienie": "3 = 2 + 1, czyli 11₂: cyfra 1 i przeniesienie 1. Cyfry 3 w systemie dwójkowym nie ma."
 },
 {
  "pytanie": "Oblicz 1011₂ + 110₂. Podaj wynik dwójkowo.",
  "odpowiedz": ["10001"],
  "wyjasnienie": "11 + 6 = 17 = 10001₂. Pisemnie: 1+0 = 1, 1+1 = 10 (0, przeniesienie), 0+1+1 = 10 (0, przeniesienie), 1+1 = 10 (0, przeniesienie), na końcu przeniesienie 1."
 },
 {
  "pytanie": "Ile wynosi B₁₆ + 7₁₆?",
  "opcje": ["18", "12", "1C", "112"],
  "poprawna": 1,
  "wyjasnienie": "11 + 7 = 18 = 1 · 16 + 2, czyli 12₁₆. 18 to wynik dziesiętny — przeniesienie następuje przy 16, nie przy 10."
 },
 {
  "pytanie": "Co robi przesunięcie bitowe x << 3?",
  "opcje": ["Dzieli x przez 3", "Mnoży x przez 3", "Mnoży x przez 8", "Dodaje 3 zera na początku"],
  "poprawna": 2,
  "wyjasnienie": "Każde dopisane zero z prawej mnoży liczbę dwójkową przez 2, trzy zera — przez 2³ = 8."
 },
 {
  "pytanie": "Rejestr ma 8 bitów (liczby bez znaku). Co zapisze po dodaniu 250 + 10?",
  "opcje": ["260", "4", "255", "0"],
  "poprawna": 1,
  "wyjasnienie": "260 nie mieści się w zakresie 0–255. Dziewiąty bit znika, zostaje 260 − 256 = 4. To przepełnienie."
 },
 {
  "pytanie": "Jak zapisać −1 w kodzie U2 na 8 bitach?",
  "opcje": ["10000001", "11111111", "01111111", "11111110"],
  "poprawna": 1,
  "wyjasnienie": "1 = 00000001, po odwróceniu bitów 11111110, po dodaniu 1 — 11111111. 10000001 to −127, bo najstarszy bit ma wagę −128."
 },
 {
  "pytanie": "Jaki jest zakres liczb w kodzie U2 na 8 bitach?",
  "opcje": ["0 … 255", "−127 … 127", "−128 … 127", "−256 … 255"],
  "poprawna": 2,
  "wyjasnienie": "Najmniejsza to 10000000 = −128, największa 01111111 = 127. Liczb jest razem 256, ale zero zajmuje jedno miejsce po stronie nieujemnych."
 },
 {
  "pytanie": "Dlaczego procesor z kodem U2 nie potrzebuje osobnego układu do odejmowania?",
  "opcje": [
   "Bo odejmowanie a − b to dodanie a i liczby przeciwnej do b, a przeniesienie poza ostatni bit się pomija",
   "Bo procesory nie umieją odejmować",
   "Bo w U2 nie ma liczb ujemnych",
   "Bo odejmowanie wykonuje system operacyjny"
  ],
  "poprawna": 0,
  "wyjasnienie": "Liczbę przeciwną w U2 dostaje się, odwracając bity i dodając 1 — a potem wystarczy zwykły sumator. Przykład: 7 + (−5) = 00000111 + 11111011 = 1 00000010 → 2."
 }
]
</script>
</div>

## Karta pracy

Wypełnij kartę na tej stronie, a potem pobierz gotowy dokument Worda i oddaj
go przez **Zadania domowe w dzienniku VULCAN** — termin: najbliższa lekcja.
Do zrzutów ekranu wystarczy klawisz ++print-screen++ albo ++win+shift+s++.

<div class="kp-podsumowanie" data-karta="dzialania-w-systemach-liczbowych"></div>

<span id="karta" class="kp-kotwica"></span>

???+ karta "Rozwiń kartę pracy"

    <div class="karta-pracy" data-karta="dzialania-w-systemach-liczbowych"></div>

---

*Przykłady i testy szkieletu uruchomiono w Pythonie 3 w grudniu 2026 r.*

Poprzedni temat: [Czy ta liczba jest pierwsza?](liczby-pierwsze.md) ·
następny: [Algorytm Euklidesa i działania na ułamkach](algorytm-euklidesa.md).
