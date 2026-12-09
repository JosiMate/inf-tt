# Czy ta liczba jest pierwsza?

!!! abstract "O tym temacie"

    **3 godziny lekcyjne** · Dział VI. Algorytmika i programowanie w języku
    Python · podstawa programowa **I.2a, I.3, II.1**

    Liczby pierwsze są fundamentem kryptografii z kluczem publicznym, którą
    poznałeś przy HTTPS: algorytm RSA opiera się na tym, że pomnożyć dwie
    wielkie liczby pierwsze jest łatwo, a rozłożyć wynik z powrotem —
    praktycznie niewykonalnie. W tym temacie napiszesz test pierwszości
    i zobaczysz, jak jedna obserwacja matematyczna zmniejsza pracę programu
    **tysiąc razy**. Poznasz też rozkład na czynniki i sito Eratostenesa —
    algorytm sprzed ponad dwóch tysięcy lat, który wciąż jest najprostszym
    sposobem na znalezienie wielu liczb pierwszych naraz.

    ??? abstract "Plan trzech lekcji"

        | Lekcja | Sekcje | Ćwiczenia |
        | :---: | --- | --- |
        | 1 | 1–3: definicja, algorytm naiwny, sprawdzanie do √n | 1–3 |
        | 2 | 4–5: pomiar liczby dzieleń, rozkład na czynniki pierwsze | 4 |
        | 3 | 6: sito Eratostenesa, hipoteza Goldbacha | 5–6 |

??? rozgrzewka "Na rozgrzewkę — 3 minuty, bez zaglądania"

    Odpowiedz w zeszycie, zanim zaczniesz nowy temat. Odpowiedzi rozwiń
    dopiero wtedy, gdy wszyscy skończą — nie liczą się do oceny.

    1. **Z poprzedniej lekcji.** Dlaczego funkcja sprawdzająca palindrom porównuje znaki tylko do połowy napisu?
    2. **Sprzed kilku tygodni.** Co wypisze `print(91 % 7, 91 // 7)`?
    3. **Z dawniejszych tematów.** Ile kluczy ma szyfrowanie asymetryczne i który z nich możesz bez obaw wysłać każdemu?

    ??? success "Odpowiedzi"

        1. Każda para jest porównana raz — porównanie `[i]` z `[n−1−i]` w drugiej połowie powtórzyłoby te z pierwszej. Dziś zobaczysz podobny pomysł przy dzielnikach.
        2. `0 13` — 91 = 7 · 13, więc dzieli się przez 7 bez reszty. 91 wygląda na liczbę pierwszą, ale nią nie jest.
        3. Dwa: publiczny i prywatny. Publiczny można dać każdemu — dziś zobaczysz, że w RSA powstaje on z liczb pierwszych.

!!! success "Kryteria sukcesu — sprawdź się na koniec tematu"

    Po tym temacie:

    1. Podam definicję liczby pierwszej i rozstrzygnę przypadki brzegowe: 0, 1, 2.
    2. Napiszę funkcję sprawdzającą, czy liczba jest pierwsza, i policzę, ile dzieleń wykonuje.
    3. Uzasadnię, dlaczego wystarczy sprawdzać dzielniki do `√n`, i zapiszę ten warunek bez pierwiastka: `d * d <= n`.
    4. Rozłożę liczbę na czynniki pierwsze — na kartce i programem.
    5. Wykreślę liczby złożone sitem Eratostenesa i powiem, kiedy sito jest lepsze od sprawdzania liczb po kolei.

!!! tip "Przykłady uruchomisz na tej stronie"

    Pod przykładami są okienka z Pythonem: zmień kod i kliknij **▶ Uruchom**
    (albo ++ctrl+enter++). **Zanim klikniesz, przewiduj** wynik — sprawdzisz
    go w ramce „Przewiduj, potem sprawdź wynik”. Pod ćwiczeniami są
    podpowiedzi; odsłaniaj je po kolei, dopiero gdy utkniesz.

---

## 1. Liczba pierwsza

**Liczba pierwsza** to liczba naturalna większa od 1, która ma dokładnie dwa
dzielniki: 1 i samą siebie. Liczba większa od 1, która nie jest pierwsza, to
**liczba złożona**.

| Liczba | Dzielniki | Rodzaj |
| :---: | --- | --- |
| 0, 1 | — | ani pierwsza, ani złożona |
| 2 | 1, 2 | pierwsza — **jedyna parzysta** |
| 9 | 1, 3, 9 | złożona |
| 13 | 1, 13 | pierwsza |
| 91 | 1, 7, 13, 91 | złożona — choć „wygląda” na pierwszą |
| 2027 | 1, 2027 | pierwsza |

Podzielność sprawdzasz resztą z dzielenia: `d` dzieli `n`, gdy `n % d == 0`.

---

## 2. Algorytm naiwny

Najprostszy pomysł wynika wprost z definicji: sprawdź wszystkie możliwe
dzielniki od 2 do `n − 1`. Jeśli żaden nie dzieli `n` — liczba jest pierwsza.

```python
def pierwsza_naiwnie(n):
    if n < 2:
        return False
    for d in range(2, n):
        if n % d == 0:
            return False
    return True

print(pierwsza_naiwnie(13), pierwsza_naiwnie(91), pierwsza_naiwnie(1))
print(pierwsza_naiwnie(2))
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    True False False
    True
    ```

    Dla `n = 2` zakres `range(2, 2)` jest pusty — pętla nie wykona się
    ani razu i funkcja zwróci `True`. Tak ma być.

Algorytm jest poprawny, ale dla liczby pierwszej wykonuje `n − 2` dzieleń.
Dla liczby z 12 cyframi to bilion dzieleń.

---

## 3. Wystarczy do pierwiastka

Dzielniki występują **w parach**: jeśli `d` dzieli `n`, to `n / d` też.
Dla 36: `1·36, 2·18, 3·12, 4·9, 6·6`. W każdej parze jedna liczba jest
**nie większa niż `√n`** — gdyby obie były większe, ich iloczyn byłby
większy od `n`.

Wniosek: **jeśli `n` ma jakiś dzielnik poza 1 i sobą, to ma taki dzielnik
`d ≤ √n`.** Wystarczy szukać do pierwiastka. Żeby nie liczyć pierwiastka
(i nie ryzykować błędów zaokrągleń), warunek `d ≤ √n` zapisujemy jako
`d * d <= n`.

```python
def pierwsza(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d = d + 1
    return True

print(pierwsza(97), pierwsza(91), pierwsza(25))
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    True False False
    ```

    Dla 97 pętla sprawdza `d = 2, 3, …, 9` (bo `10 · 10 = 100 > 97`) —
    8 dzieleń zamiast 95.

!!! example "Przewiduj"

    Co by się stało, gdyby w warunku pętli było `d * d < n` zamiast `<=`?
    Podaj liczbę, dla której wynik byłby zły.

    ??? success "Przewiduj, potem sprawdź wynik"

        Dla **kwadratów liczb pierwszych** pętla nie sprawdziłaby jedynego
        dzielnika: dla `25` skończyłaby się na `d = 4` (bo `5 · 5 < 25` jest
        fałszem) i uznała 25 za pierwszą. Test brzegowy: 4, 9, 25, 49.

---

## 4. Ile to zmienia

Liczba dzieleń dla kilku liczb pierwszych (dla liczb pierwszych jest
największa — algorytm musi sprawdzić wszystko):

| n | naiwnie (`n − 2`) | do `√n` |
| ---: | ---: | ---: |
| 97 | 95 | 8 |
| 9 973 | 9 971 | 98 |
| 99 991 | 99 989 | 315 |
| 1 000 003 | 1 000 001 | 999 |

Dla liczby z siedmioma cyframi różnica to tysiąc razy. Te liczby wypisze
funkcja `porownaj()` ze szkieletu ćwiczeń, gdy uzupełnisz w nim obie
funkcje.

!!! info "A RSA?"

    Liczby pierwsze w RSA mają po kilkaset cyfr. Dla nich nawet sprawdzanie
    do `√n` trwałoby dłużej niż istnieje Wszechświat — w praktyce używa się
    testów probabilistycznych, które z ogromną pewnością odpowiadają „tak”
    albo „nie” bez szukania dzielnika. Rozkład iloczynu dwóch takich liczb
    na czynniki jest wciąż poza zasięgiem komputerów — i na tym opiera się
    bezpieczeństwo RSA.

---

## 5. Rozkład na czynniki pierwsze

Każdą liczbę naturalną większą od 1 da się zapisać jako iloczyn liczb
pierwszych — i to tylko na jeden sposób (z dokładnością do kolejności).
Algorytm: dziel przez najmniejszy dzielnik tak długo, jak się da, potem
szukaj następnego.

| n | dzielnik | czynnik |
| :---: | :---: | :---: |
| 360 | 2 | 2 |
| 180 | 2 | 2 |
| 90 | 2 | 2 |
| 45 | 3 | 3 |
| 15 | 3 | 3 |
| 5 | — | 5 |

`360 = 2 · 2 · 2 · 3 · 3 · 5 = 2³ · 3² · 5`. Ten sam pomysł z `d * d <= n`
działa i tutaj: gdy `d · d` przekroczy to, co zostało z `n`, a zostało
więcej niż 1 — reszta jest ostatnim czynnikiem pierwszym.

!!! example "Przewiduj"

    Rozłóż na czynniki 1001 i 2026.

    ??? success "Przewiduj, potem sprawdź wynik"

        `1001 = 7 · 11 · 13`, `2026 = 2 · 1013` (1013 jest pierwsza).

---

## 6. Sito Eratostenesa

Gdy potrzebujesz **wszystkich** liczb pierwszych do `n`, sprawdzanie każdej
po kolei jest marnotrawstwem. Eratostenes z Cyreny (III w. p.n.e.)
zaproponował odwrotny pomysł — **wykreślać wielokrotności**:

1. Wypisz liczby od 2 do `n`.
2. Weź najmniejszą niewykreśloną liczbę `p` — jest pierwsza.
3. Wykreśl jej wielokrotności, zaczynając od `p · p` (mniejsze wykreśliły już mniejsze liczby pierwsze).
4. Powtarzaj, dopóki `p · p ≤ n`. Co zostało niewykreślone — to liczby pierwsze.

Dla `n = 30`: dwójka wykreśla 4, 6, 8, …, trójka — 9, 15, 21, 27 (6, 12, … są
już wykreślone), piątka — 25. Szóstki nie ma, bo `6 · 6 > 30`. Zostaje
2, 3, 5, 7, 11, 13, 17, 19, 23, 29.

W programie sito to lista wartości logicznych: `jest_pierwsza[k]` mówi,
czy liczba `k` nie została jeszcze wykreślona.

```python
n = 30
jest_pierwsza = [True] * (n + 1)
jest_pierwsza[0] = jest_pierwsza[1] = False
print(jest_pierwsza[:6])
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    [False, False, True, True, True, True]
    ```

    `[True] * (n + 1)` tworzy listę 31 wartości — po jednej dla każdej
    liczby od 0 do 30, więc indeks to sama liczba. Wykreślanie dopiszesz
    w ćwiczeniu 5.

!!! warning "Najczęstsze błędy"

    | Objaw | Przyczyna | Co zrobić |
    | --- | --- | --- |
    | 1 jest „pierwsza” | brak warunku dla `n < 2` | `if n < 2: return False` na początku |
    | 25, 49 są „pierwsze” | `d * d < n` zamiast `<=` | test brzegowy na kwadratach liczb pierwszych |
    | 9 jest „pierwsza” | `return True` w pętli, po pierwszym niepodzielnym `d` | `return True` dopiero po pętli |
    | `range(2, sqrt(n))` — `TypeError` | `sqrt` daje liczbę rzeczywistą | `while d * d <= n` |
    | rozkład gubi ostatni czynnik (`998 → [2]`) | pętla skończyła się, a zostało `n > 1` | po pętli `if n > 1: dopisz n` |
    | sito: `IndexError` | lista ma `n` elementów zamiast `n + 1` | `[True] * (n + 1)` |

---

## Ćwiczenia

Pobierz szkielet z gotowymi testami. Uzupełniasz pięć funkcji — dwie
ostatnie na ocenę wyższą. Minimum dla wszystkich: ćwiczenia 1–3.

[:material-language-python: Szkielet z testami (.py)](../pliki/pierwsze-szkielet.py){ .md-button .md-button--primary download="pierwsze-szkielet.py" }

W okienku niżej ten sam szkielet jest już wczytany: uzupełniasz funkcje,
a **▶ Uruchom** wykonuje cały plik razem z testami. Okienko pamięta twój kod
tylko w tej przeglądarce — na koniec lekcji zapisz go przyciskiem
**⤓ Zapisz .py**.

<div class="py-konsola" data-plik="../../pliki/pierwsze-szkielet.py" data-nazwa="pierwsze.py"></div>

!!! note "Ćwiczenie 1. Na kartce"

    1. Które z liczb są pierwsze: 51, 53, 57, 59, 87, 89, 221? Dla złożonych podaj dzielnik.
    2. Do jakiej liczby trzeba sprawdzać dzielniki dla `n = 221`? A dla `n = 2027`? Ile dzieleń wykona `pierwsza` dla 2027?
    3. Rozłóż na czynniki: 84, 2310, 9999.
    4. Przeprowadź sito Eratostenesa dla `n = 50` — wypisz, które liczby wykreśla każda liczba pierwsza.

!!! note "Ćwiczenie 2. Algorytm naiwny z licznikiem"

    Uzupełnij `pierwsza_naiwnie` (zadanie 1). Funkcja zwraca **parę**:
    czy liczba jest pierwsza i ile dzieleń wykonała. Licznik zwiększaj tuż
    przed sprawdzeniem `n % d`.

    ??? tip "Podpowiedź 1"

        Weź funkcję z sekcji 2 i dopisz licznik. Co zwrócić dla `n < 2`?

    ??? tip "Podpowiedź 2"

        Zamiast `return False` piszesz `return False, dzielenia` — para wartości.

    ??? tip "Podpowiedź 3"

        `if n < 2: return False, 0` → `for d in range(2, n):` → `dzielenia += 1` → `if n % d == 0: return False, dzielenia`; po pętli `return True, dzielenia`.

!!! note "Ćwiczenie 3. Do pierwiastka"

    Uzupełnij `pierwsza` (zadanie 2). Gdy oba zadania przechodzą, dopisz na
    końcu pliku `porownaj()` i sprawdź, że liczby zgadzają się z tabelą
    z sekcji 4.

    ??? tip "Podpowiedź 1"

        Przepisz funkcję z sekcji 3 i dodaj licznik jak w ćwiczeniu 2.

    ??? tip "Podpowiedź 2"

        Pętla `while d * d <= n:` — pamiętaj o `d = d + 1` na końcu jej wnętrza.

    ??? tip "Podpowiedź 3"

        Licznik zwiększasz w pętli `while`, przed `if n % d == 0`. Dla 9 wynik to `(False, 2)`: sprawdzone `d = 2` i `d = 3`.

!!! note "Ćwiczenie 4. Rozkład na czynniki (na ocenę dobrą)"

    Uzupełnij `rozklad` (zadanie 3). W karcie pracy wyjaśnij, dlaczego
    w rozkładzie nie pojawi się nigdy liczba złożona, choć pętla sprawdza
    też dzielniki takie jak 4, 6, 9.

    ??? tip "Podpowiedź 1"

        Dwie pętle: zewnętrzna przesuwa `d`, wewnętrzna dzieli przez `d`, dopóki się da.

    ??? tip "Podpowiedź 2"

        Wewnętrzna: `while n % d == 0:` → `czynniki.append(d)` → `n = n // d`. Zewnętrzna: `while d * d <= n:`.

    ??? tip "Podpowiedź 3"

        Po zewnętrznej pętli: `if n > 1: czynniki.append(n)` — to, co zostało, jest liczbą pierwszą.

!!! note "Ćwiczenie 5. Sito Eratostenesa (na ocenę bardzo dobrą)"

    Uzupełnij `sito` (zadanie 4). Potem w osobnym okienku policz, ile jest
    liczb pierwszych mniejszych od 100, od 1000 i od miliona. Wyniki zapisz
    w karcie pracy.

    ??? tip "Podpowiedź 1"

        Zacznij od listy z sekcji 6. Co zrobić dla `n < 2`, żeby nie było błędu?

    ??? tip "Podpowiedź 2"

        Wykreślanie wielokrotności `p` od `p * p` co `p`: `for k in range(p * p, n + 1, p): jest_pierwsza[k] = False`.

    ??? tip "Podpowiedź 3"

        Zewnętrzna pętla `p = 2`, `while p * p <= n:`, w środku `if jest_pierwsza[p]:` i wykreślanie, na końcu `p += 1`.
        Wynik: `[k for k in range(n + 1) if jest_pierwsza[k]]` albo pętla z `append`.

!!! note "Ćwiczenie 6. Hipoteza Goldbacha (na ocenę bardzo dobrą)"

    Christian Goldbach w 1742 r. zauważył, że każda parzysta liczba większa
    od 2 wydaje się sumą dwóch liczb pierwszych. Do dziś nikt tego nie
    udowodnił — ani nie znalazł kontrprzykładu. Uzupełnij `goldbach`
    (zadanie 5) i sprawdź hipotezę dla wszystkich parzystych liczb od 4 do
    10 000.

    ??? tip "Podpowiedź 1"

        Sprawdzaj `p = 2, 3, 4, …` po kolei. Kiedy para `(p, n − p)` jest dobra?

    ??? tip "Podpowiedź 2"

        Gdy `p` i `n - p` są pierwsze. Pętla do `n // 2`, żeby `p ≤ q`.

    ??? tip "Podpowiedź 3"

        `for p in range(2, n // 2 + 1): if pierwsza(p)[0] and pierwsza(n - p)[0]: return (p, n - p)` — `[0]`, bo `pierwsza` zwraca parę.

## Sprawdź się

<div class="quiz" markdown="0">
<script type="application/json">
[
 {
  "pytanie": "Która liczba NIE jest pierwsza?",
  "opcje": ["2", "53", "91", "97"],
  "poprawna": 2,
  "wyjasnienie": "91 = 7 · 13. Liczba 2 jest pierwsza — jest jedyną parzystą liczbą pierwszą."
 },
 {
  "pytanie": "Dlaczego wystarczy sprawdzać dzielniki d, dla których d · d ≤ n?",
  "opcje": [
   "Bo większe dzielniki nie istnieją",
   "Bo dzielniki występują w parach d i n / d, a w każdej parze jeden jest nie większy niż √n",
   "Bo liczby pierwsze są małe",
   "Bo tak jest szybciej, choć czasem daje zły wynik"
  ],
  "poprawna": 1,
  "wyjasnienie": "Gdyby oba dzielniki z pary były większe od √n, ich iloczyn przekroczyłby n. Metoda jest więc zawsze poprawna, a nie tylko szybka."
 },
 {
  "pytanie": "Ile dzieleń wykona funkcja sprawdzająca do pierwiastka (warunek d * d <= n) dla n = 97?",
  "odpowiedz": ["8"],
  "wyjasnienie": "Sprawdza d = 2, 3, …, 9, bo 9 · 9 = 81 ≤ 97, a 10 · 10 = 100 > 97. Żadne nie dzieli 97."
 },
 {
  "pytanie": "Funkcja ma warunek while d * d < n. Którą liczbę złożoną uzna za pierwszą?",
  "opcje": ["15", "21", "49", "50"],
  "poprawna": 2,
  "wyjasnienie": "Dla 49 pętla kończy się na d = 6, bo 7 · 7 < 49 jest fałszem. Jedyny dzielnik — 7 — nie zostaje sprawdzony. 15, 21 i 50 mają dzielniki mniejsze od swojego pierwiastka."
 },
 {
  "pytanie": "Jaki jest rozkład 360 na czynniki pierwsze?",
  "opcje": ["2 · 3 · 5 · 12", "2³ · 3² · 5", "2² · 3³ · 5", "6 · 6 · 10"],
  "poprawna": 1,
  "wyjasnienie": "360 = 2 · 2 · 2 · 3 · 3 · 5. W pozostałych odpowiedziach są liczby złożone (12, 6, 10) albo złe wykładniki."
 },
 {
  "pytanie": "Od której liczby sito Eratostenesa zaczyna wykreślać wielokrotności liczby pierwszej p?",
  "opcje": ["Od 2p", "Od p · p", "Od p + 1", "Od p"],
  "poprawna": 1,
  "wyjasnienie": "Mniejsze wielokrotności (2p, 3p, …, (p − 1)p) mają mniejszy dzielnik pierwszy i zostały już wykreślone. Od p nie wolno — p jest pierwsza."
 },
 {
  "pytanie": "Kiedy sito Eratostenesa jest lepsze od sprawdzania liczb po kolei funkcją pierwsza(n)?",
  "opcje": [
   "Gdy trzeba sprawdzić jedną bardzo dużą liczbę",
   "Gdy potrzebne są wszystkie liczby pierwsze z zakresu od 2 do n",
   "Nigdy",
   "Gdy n jest liczbą pierwszą"
  ],
  "poprawna": 1,
  "wyjasnienie": "Sito za jednym razem rozstrzyga wszystkie liczby do n, ale potrzebuje listy długości n + 1. Dla jednej wielkiej liczby lista byłaby ogromna — tam lepszy jest test do √n."
 },
 {
  "pytanie": "Ile jest liczb pierwszych mniejszych od 30?",
  "odpowiedz": ["10"],
  "wyjasnienie": "2, 3, 5, 7, 11, 13, 17, 19, 23, 29 — tyle zostaje po wykreśleniu wielokrotności 2, 3 i 5."
 }
]
</script>
</div>

## Karta pracy

Wypełnij kartę na tej stronie, a potem pobierz gotowy dokument Worda i oddaj
go przez **Zadania domowe w dzienniku VULCAN** — termin: najbliższa lekcja.
Do zrzutów ekranu wystarczy klawisz ++print-screen++ albo ++win+shift+s++.

<div class="kp-podsumowanie" data-karta="liczby-pierwsze"></div>

<span id="karta" class="kp-kotwica"></span>

???+ karta "Rozwiń kartę pracy"

    <div class="karta-pracy" data-karta="liczby-pierwsze"></div>

---

*Liczby dzieleń w sekcji 4 policzono funkcjami ze szkieletu ćwiczeń
w grudniu 2026 r. Hipotezę Goldbacha komputerowo sprawdzono dla bardzo
dużych liczb, ale wciąż nie jest udowodniona.*

Poprzedni temat: [Czy to jest palindrom?](palindromy.md) ·
następny: [Działania na liczbach w systemach innych niż dziesiętny](dzialania-w-systemach-liczbowych.md).
