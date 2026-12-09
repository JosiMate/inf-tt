# Czy to jest palindrom?

!!! abstract "O tym temacie"

    **2 godziny lekcyjne** · Dział VI. Algorytmika i programowanie w języku
    Python · podstawa programowa **I.2b, I.3, II.1**

    `kajak`, `potop`, `12321`, „Kobyła ma mały bok” — **palindrom** czyta się
    tak samo od początku i od końca. Sprawdzenie tego to jedno z najprostszych
    zadań na napisach, ale świetnie uczy pracy z **indeksami**: skąd wziąć
    ostatni znak, gdzie jest środek, kiedy można przestać porównywać. Na
    końcu połączysz ten temat z poprzednim i poszukasz liczb, które są
    palindromami w systemie dwójkowym.

    ??? abstract "Plan dwóch lekcji"

        | Lekcja | Sekcje | Ćwiczenia |
        | :---: | --- | --- |
        | 1 | 1–3: napisy i indeksy, odwracanie, porównywanie od końców | 1–3 |
        | 2 | 4–5: zdania-palindromy, palindromy liczbowe | 4–6 |

??? rozgrzewka "Na rozgrzewkę — 3 minuty, bez zaglądania"

    Odpowiedz w zeszycie, zanim zaczniesz nowy temat. Odpowiedzi rozwiń
    dopiero wtedy, gdy wszyscy skończą — nie liczą się do oceny.

    1. **Z poprzedniej lekcji.** Zamień 9 na system dwójkowy dzieleniem z resztą.
    2. **Sprzed kilku tygodni.** Jakie numery mają w tabeli ASCII litery `A` i `a`?
    3. **Z dawniejszych tematów.** Zaszyfruj słowo `KAJAK` szyfrem Cezara z kluczem 1.

    ??? success "Odpowiedzi"

        1. Reszty 1, 0, 0, 1 czytane od końca: `1001₂`. Zauważ, że od tyłu czyta się tak samo — dziś do tego wrócimy.
        2. `A` — 65, `a` — 97. Dla komputera to różne znaki, więc `Kajak` i `kajak` nie są tym samym napisem.
        3. `LBKBL` — każda litera przesunięta o jedno miejsce. Też czyta się tak samo od końca.

!!! success "Kryteria sukcesu — sprawdź się na koniec tematu"

    Po tym temacie:

    1. Odczytam znak napisu po indeksie, także od końca, i policzę indeks znaku stojącego naprzeciw `i`-tego.
    2. Napiszę pętlą funkcję odwracającą napis.
    3. Napiszę funkcję sprawdzającą palindrom, która porównuje znaki od końców do środka i kończy przy pierwszej różnicy.
    4. Przygotuję zdanie do sprawdzenia: usunę spacje i znaki przestankowe, ujednolicę wielkość liter.
    5. Sprawdzę, czy liczba jest palindromem w systemie o podanej podstawie.

!!! tip "Przykłady uruchomisz na tej stronie"

    Pod przykładami są okienka z Pythonem: zmień kod i kliknij **▶ Uruchom**
    (albo ++ctrl+enter++). **Zanim klikniesz, przewiduj** wynik — sprawdzisz
    go w ramce „Przewiduj, potem sprawdź wynik”. Pod ćwiczeniami są
    podpowiedzi; odsłaniaj je po kolei, dopiero gdy utkniesz.

---

## 1. Napis i jego indeksy

Napis to ciąg znaków ponumerowanych **od zera**. Ostatni znak ma indeks
`len(napis) - 1`. Python pozwala też liczyć od końca indeksami ujemnymi.

| znak | k | a | j | a | k |
| --- | :---: | :---: | :---: | :---: | :---: |
| indeks | 0 | 1 | 2 | 3 | 4 |
| indeks od końca | −5 | −4 | −3 | −2 | −1 |

```python
napis = "kajak"
print(len(napis), napis[0], napis[-1])
print(napis[1:4])
print(napis[len(napis) - 1 - 1])
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    5 k k
    aja
    a
    ```

    `napis[1:4]` to **wycinek**: znaki o indeksach 1, 2, 3 (bez 4).
    `napis[len(napis) - 1 - i]` to znak stojący **naprzeciw** znaku `i` —
    tu dla `i = 1` znak o indeksie 3.

Ten ostatni wzór jest kluczem do całego tematu: znak o indeksie `i` ma
naprzeciw siebie znak o indeksie `n - 1 - i`, gdzie `n = len(napis)`.

---

## 2. Pomysł pierwszy: odwróć i porównaj

Palindrom to napis równy swojemu odwróceniu. Odwrócić napis można pętlą —
każdy kolejny znak dopisujemy **z przodu** wyniku:

```python
def odwroc(napis):
    wynik = ""
    for znak in napis:
        wynik = znak + wynik
    return wynik

print(odwroc("Python"))
print(odwroc("kajak") == "kajak")
print(odwroc("Kajak") == "Kajak")
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    nohtyP
    True
    False
    ```

    `Kajak` od końca to `kajaK` — wielka i mała litera to dla komputera
    różne znaki. Tym zajmiesz się w sekcji 4.

W Pythonie odwrócenie jest wbudowane: `napis[::-1]` (wycinek z krokiem −1).
To wygodne, ale ma wadę algorytmiczną: zawsze buduje **cały** nowy napis
i porównuje **wszystkie** znaki, nawet gdy różnica jest na pierwszej
pozycji.

---

## 3. Pomysł drugi: porównuj od końców do środka

Wystarczy porównać pierwszy znak z ostatnim, drugi z przedostatnim i tak
dalej — **do połowy**. Przy pierwszej różnicy wiadomo już, że to nie
palindrom.

```text
k a j a k        n = 5, porównania: [0]–[4], [1]–[3]; środek [2] nie ma pary
↑ ↑   ↑ ↑
```

```python
def czy_palindrom(napis):
    n = len(napis)
    for i in range(n // 2):
        print("porównuję", napis[i], napis[n - 1 - i])
        if napis[i] != napis[n - 1 - i]:
            return False
    return True

print(czy_palindrom("potop"))
print(czy_palindrom("parasol"))
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    porównuję p p
    porównuję o o
    True
    porównuję p l
    False
    ```

    Dla `potop` (5 znaków) dwa porównania, środkowe `t` nie ma pary. Dla
    `parasol` wystarczyło jedno — `return False` kończy funkcję od razu.

| Napis długości `n` | odwróć i porównaj | od końców do środka |
| --- | :---: | :---: |
| palindrom | buduje napis z `n` znaków, `n` porównań | `n // 2` porównań |
| różnica na pierwszej pozycji | to samo | 1 porównanie |

!!! example "Przewiduj"

    Ile porównań wykona `czy_palindrom` dla napisu z 1000 liter `a`? A dla
    napisu jednoznakowego i pustego — co zwróci?

    ??? success "Przewiduj, potem sprawdź wynik"

        Dla 1000 liter `a` — **500** porównań. Dla `"a"` i `""` pętla
        `range(0)` nie wykona się ani razu, więc funkcja zwróci `True` —
        i słusznie: takie napisy czyta się tak samo z obu stron.

---

## 4. Zdania-palindromy

„Kobyła ma mały bok.” jest palindromem dopiero wtedy, gdy pominiesz spacje,
kropkę i wielkość liter. Najpierw trzeba więc **oczyścić** napis — i dopiero
oczyszczony sprawdzić tą samą funkcją. Przydadzą się dwie metody napisów:

| Metoda | Co robi | Przykład |
| --- | --- | --- |
| `znak.isalnum()` | `True`, gdy znak jest literą (także polską) albo cyfrą | `"ł".isalnum()` → `True`, `"!".isalnum()` → `False` |
| `napis.lower()` | zamienia wielkie litery na małe | `"Kobyła".lower()` → `"kobyła"` |

```python
zdanie = "Kobyła ma mały bok."
czyste = ""
for znak in zdanie:
    if znak.isalnum():
        czyste = czyste + znak.lower()
print(czyste)
print(czyste == czyste[::-1])
```

<div class="py-konsola"></div>

??? success "Przewiduj, potem sprawdź wynik"

    ```text
    kobyłamamałybok
    True
    ```

Sprawdź w okienku inne polskie palindromy: „A to kanapa pana Kota”,
„Zakopane na pokaz”, „Ile Roman ładny dyndał na moreli?”.

---

## 5. Palindromy liczbowe

Liczba `12321` jest palindromem, bo jej zapis dziesiętny jest palindromem.
Ale ta sama liczba ma też zapis dwójkowy, ósemkowy… — i w każdym może być
inaczej. `9 = 1001₂` jest palindromem w obu systemach, `10 = 1010₂` — w żadnym.

Algorytm łączy dwa tematy: **zamień liczbę na napis w systemie `p`**
(dzielenie z resztą), **sprawdź, czy napis jest palindromem**.

!!! example "Przewiduj"

    Liczba 585 jest palindromem dziesiętnym. Czy jest też palindromem
    w systemie dwójkowym? `585 = 512 + 64 + 8 + 1`.

    ??? success "Przewiduj, potem sprawdź wynik"

        Wagi 512, 64, 8 i 1 to pozycje 9, 6, 3 i 0, więc `585 = 1001001001₂`
        — **tak**, to palindrom w obu systemach.

!!! warning "Najczęstsze błędy"

    | Objaw | Przyczyna | Co zrobić |
    | --- | --- | --- |
    | `IndexError: string index out of range` | indeks `n - i` zamiast `n - 1 - i` | ostatni znak ma indeks `n - 1` |
    | `odwroc("kot")` daje `kot` | znak dopisany na koniec: `wynik + znak` | dopisuj z przodu: `znak + wynik` |
    | funkcja zwraca `True` dla `abca` | `return True` wewnątrz pętli, po pierwszym zgodnym porównaniu | `return True` dopiero **po** pętli |
    | `Kajak` nie jest palindromem | wielka i mała litera to różne znaki | `lower()` przed sprawdzeniem |
    | zdanie nigdy nie jest palindromem | spacje i znaki przestankowe zostały | oczyść napis: `isalnum()` |

---

## Ćwiczenia

Pobierz szkielet z gotowymi testami. Uzupełniasz pięć funkcji — dwie
ostatnie na ocenę wyższą. Minimum dla wszystkich: ćwiczenia 1–3.

[:material-language-python: Szkielet z testami (.py)](../pliki/palindrom-szkielet.py){ .md-button .md-button--primary download="palindrom-szkielet.py" }

W okienku niżej ten sam szkielet jest już wczytany: uzupełniasz funkcje,
a **▶ Uruchom** wykonuje cały plik razem z testami. Okienko pamięta twój kod
tylko w tej przeglądarce — na koniec lekcji zapisz go przyciskiem
**⤓ Zapisz .py**.

<div class="py-konsola" data-plik="../../pliki/palindrom-szkielet.py" data-nazwa="palindrom.py"></div>

!!! note "Ćwiczenie 1. Na kartce"

    1. Dla napisu `rotator` wypisz pary indeksów porównywanych przez `czy_palindrom` i policz porównania.
    2. Ile porównań wykona `czy_palindrom` dla `kajakarz`? Przy której parze kończy?
    3. Które liczby od 1 do 20 są palindromami w systemie dwójkowym? Wypisz je razem z zapisem.

!!! note "Ćwiczenie 2. Odwracanie i palindrom"

    Uzupełnij w szkielecie funkcje `odwroc` i `czy_palindrom` (zadania 1 i 2).
    Nie używaj `[::-1]`. Wszystkie testy obu zadań mają przechodzić.

    ??? tip "Podpowiedź 1"

        `odwroc` przepisz z sekcji 2, `czy_palindrom` — z sekcji 3, bez wiersza z `print`.

    ??? tip "Podpowiedź 2"

        W `czy_palindrom` pętla idzie tylko do połowy: `range(n // 2)`. Gdzie stoi `return True`?

    ??? tip "Podpowiedź 3"

        `for i in range(n // 2):` → `if napis[i] != napis[n - 1 - i]: return False`; po pętli, bez wcięcia pod `for`: `return True`.

!!! note "Ćwiczenie 3. Zdania"

    Uzupełnij `oczysc` (zadanie 3). Funkcja `czy_palindrom_zdanie` jest
    gotowa — zadziała, gdy zadziałają twoje funkcje. Sprawdź też własne
    zdania-palindromy w osobnym okienku z sekcji 4.

    ??? tip "Podpowiedź 1"

        Przejdź pętlą po znakach i zostaw tylko niektóre. Które?

    ??? tip "Podpowiedź 2"

        Znak zostaje, gdy `znak.isalnum()`. Dopisz go już jako małą literę.

    ??? tip "Podpowiedź 3"

        `for znak in tekst:` → `if znak.isalnum(): wynik = wynik + znak.lower()`.

!!! note "Ćwiczenie 4. Palindromy w innych systemach (na ocenę dobrą)"

    Uzupełnij `czy_palindrom_w_systemie` (zadanie 4). Dzielenie z resztą
    znasz z poprzedniego tematu — tu podstawy są najwyżej 10, więc cyfra to
    `str(n % p)`. Liczba 0 jest palindromem.

    Potem w osobnym okienku wypisz wszystkie liczby od 1 do 1000, które są
    palindromami **jednocześnie** w systemie dziesiętnym i dwójkowym. Ile ich
    jest? Wynik zapisz w karcie pracy.

    ??? tip "Podpowiedź 1"

        Dwa kroki: zbuduj napis z cyframi liczby w systemie `p`, potem sprawdź go funkcją z zadania 2.

    ??? tip "Podpowiedź 2"

        `while n > 0:` → `napis = str(n % p) + napis` → `n = n // p`. Przed pętlą obsłuż `n == 0`.

    ??? tip "Podpowiedź 3"

        Na końcu `return czy_palindrom(napis)`. Do wypisania liczb:
        `for k in range(1, 1001): if czy_palindrom_w_systemie(k, 10) and czy_palindrom_w_systemie(k, 2): print(k)`.

!!! note "Ćwiczenie 5. Najdłuższy palindrom (na ocenę bardzo dobrą)"

    Uzupełnij `najdluzszy_palindrom` (zadanie 5). Wskazówka jest
    w docstringu: środkiem palindromu może być znak (`aka`) albo przerwa
    między dwoma znakami (`anna`). W karcie pracy policz, ile środków
    sprawdza twoja funkcja dla napisu długości `n`.

    ??? tip "Podpowiedź 1"

        Zacznij od palindromów nieparzystej długości: dla każdego `i` ustaw `l = p = i` i rozszerzaj, dopóki `napis[l] == napis[p]`.

    ??? tip "Podpowiedź 2"

        Rozszerzanie: `while l >= 0 and p < len(napis) and napis[l] == napis[p]: l -= 1; p += 1`. Po pętli palindrom to `napis[l + 1:p]`.

    ??? tip "Podpowiedź 3"

        Dla długości parzystej powtórz to samo z `l = i`, `p = i + 1`. Zapamiętuj kandydata tylko wtedy, gdy jest **dłuższy** od najlepszego — wtedy przy remisie zostaje pierwszy od lewej.

## Sprawdź się

<div class="quiz" markdown="0">
<script type="application/json">
[
 {
  "pytanie": "Napis ma długość n. Jaki indeks ma znak stojący naprzeciw znaku o indeksie i?",
  "opcje": ["n − i", "n − 1 − i", "n + i", "i − 1"],
  "poprawna": 1,
  "wyjasnienie": "Dla i = 0 musi wyjść ostatni indeks, czyli n − 1. Wzór n − i dla i = 0 daje n — poza napisem, stąd IndexError."
 },
 {
  "pytanie": "Co wypisze print(\"kajak\"[1:4])?",
  "odpowiedz": ["aja"],
  "wyjasnienie": "Wycinek [1:4] to znaki o indeksach 1, 2 i 3 — górna granica nie jest wliczana."
 },
 {
  "pytanie": "Ile porównań wykona funkcja porównująca od końców do środka dla palindromu o długości 7?",
  "opcje": ["7", "3", "4", "6"],
  "poprawna": 1,
  "wyjasnienie": "range(7 // 2) to 0, 1, 2 — trzy pary. Środkowy znak nie ma pary i nie trzeba go porównywać."
 },
 {
  "pytanie": "Funkcja ma return True wewnątrz pętli, zaraz po if z return False. Co zwróci dla \"abca\"?",
  "opcje": ["False", "True", "Błąd", "None"],
  "poprawna": 1,
  "wyjasnienie": "Pierwsza para a–a jest zgodna, więc funkcja od razu zwraca True i nie porówna b z c. return True musi stać po pętli."
 },
 {
  "pytanie": "Dlaczego \"Kajak\" == \"kajaK\" daje False?",
  "opcje": [
   "Bo napisy mają różną długość",
   "Bo K i k to różne znaki — mają różne numery w tabeli znaków",
   "Bo Python nie porównuje napisów",
   "Bo trzeba użyć is zamiast =="
  ],
  "poprawna": 1,
  "wyjasnienie": "K ma numer 75, k — 107. Żeby pominąć wielkość liter, zamienia się napis metodą lower() przed porównaniem."
 },
 {
  "pytanie": "Co zwróci \"Ż\".isalnum()?",
  "opcje": ["True", "False"],
  "poprawna": 0,
  "wyjasnienie": "isalnum() uznaje za litery także litery spoza ASCII, w tym polskie. Fałsz dają spacje i znaki przestankowe."
 },
 {
  "pytanie": "Która liczba jest palindromem w systemie dwójkowym?",
  "opcje": ["6", "10", "21", "12"],
  "poprawna": 2,
  "wyjasnienie": "21 = 10101₂ — palindrom. 6 = 110₂, 10 = 1010₂, 12 = 1100₂ — od końca czytają się inaczej."
 },
 {
  "pytanie": "Dlaczego porównywanie od końców jest lepsze niż napis == napis[::-1]?",
  "opcje": [
   "Bo daje inne wyniki",
   "Bo kończy przy pierwszej różnicy i nie buduje nowego napisu",
   "Bo działa tylko dla palindromów",
   "Bo [::-1] nie działa dla polskich liter"
  ],
  "poprawna": 1,
  "wyjasnienie": "Oba sposoby dają ten sam wynik. Różnica jest w pracy: odwrócenie zawsze kopiuje cały napis, a porównywanie od końców może skończyć po jednym kroku i robi najwyżej n // 2 porównań."
 }
]
</script>
</div>

## Karta pracy

Wypełnij kartę na tej stronie, a potem pobierz gotowy dokument Worda i oddaj
go przez **Zadania domowe w dzienniku VULCAN** — termin: najbliższa lekcja.
Do zrzutów ekranu wystarczy klawisz ++print-screen++ albo ++win+shift+s++.

<div class="kp-podsumowanie" data-karta="palindromy"></div>

<span id="karta" class="kp-kotwica"></span>

???+ karta "Rozwiń kartę pracy"

    <div class="karta-pracy" data-karta="palindromy"></div>

---

*Przykłady i testy szkieletu uruchomiono w Pythonie 3 w grudniu 2026 r.*

Poprzedni temat: [Algorytmy zamiany reprezentacji liczb](zamiana-systemow-liczbowych.md) ·
następny: [Czy ta liczba jest pierwsza?](liczby-pierwsze.md)
