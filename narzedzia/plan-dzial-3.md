# Plan — Dział III. Algorytmy numeryczne (3TT)

Źródła: `docs/klasa-3/wymagania-i-bhp.md` (blok „Dział III”, w. 375–435), podstawa programowa
z [ZPE](https://zpe.gov.pl/podstawa-programowa/szkola-ponadpodstawowa/informatyka) (wersja „rok szkolny 2025/2026”),
`docs/assets/js/python-konsola.js`, `python-worker.mjs`, `docs/assets/pyodide/CZYTAJ.txt` (stan na 2026-12-09).
Wzorzec tematu: `docs/klasa-3/wyszukiwanie-wzorca.md` + karta `docs/assets/karty/wyszukiwanie-wzorca.json`;
w obrębie działu wzorem stylu jest `reprezentacja-liczb.md`.

## Kolejność sesji (jedna sesja = jedno zadanie)

1. Błędy w obliczeniach
2. Obliczanie wartości wielomianu
3. Metody obliczeń przybliżonych
4. Rysowanie w konsoli (`turtle` w Pyodide) — **przed** Fraktalami, osobna sesja (zmiana w JS)
5. Fraktale
6. Wiesz, umiesz, zdasz 3 + wpis Działu III (3TT) w `narzedzia/zadania6.json`

Każdy temat: strona `docs/klasa-3/<plik>.md`, karta `docs/assets/karty/<plik>.json`, szkielet
`docs/pliki/<plik>-szkielet.py`, wpis w `.nav.yml` (po `reprezentacja-liczb.md`), link w `index.md`
(jak w wierszu Reprezentacji — tekst tytułu bez zmian, zmienia się tylko kolumna „Materiały”).
Proponowane nazwy plików: `bledy-w-obliczeniach`, `wartosc-wielomianu`, `metody-przyblizone`, `fraktale`,
`wiesz-umiesz-zdasz-3`.

## 1. Wymagania → tematy

Każde wymaganie przypisane do jednego tematu. „Reprezentacja” = temat gotowy (tylko dla kompletu).

| Ocena | Wymaganie (skrót) | Temat |
| :---: | --- | --- |
| 2 | ułamki o skończonym / okresowym rozwinięciu binarnym | Reprezentacja |
| 2 | stałoprzecinkowa vs zmiennoprzecinkowa | Reprezentacja |
| 2 | cecha, mantysa, postać znormalizowana | Reprezentacja |
| 2 | pojedyncza / podwójna precyzja, kod z nadmiarem | Reprezentacja |
| 2 | błąd względny i bezwzględny | **Błędy** |
| 2 | przyczyny i rodzaje błędów: reprezentacji, zaokrąglenia, przybliżenia, obcięcia | **Błędy** |
| 2 | algorytm stabilny vs niestabilny | **Błędy** |
| 2 | wyjaśnia schemat Hornera | **Wielomian** |
| 2 | na czym polegają metody obliczeń przybliżonych | **Metody** |
| 2 | czym jest fraktal | **Fraktale** |
| 2 | fraktale w przyrodzie | **Fraktale** |
| 2 | zbiór Cantora, drzewo binarne, płatek Kocha, dywan Sierpińskiego — jak powstają | **Fraktale** |
| 2 | z pomocą nauczyciela proste zadania z działu | **WUZ** |
| 3 | rozwinięcie binarne ułamka | Reprezentacja |
| 3 | postać znormalizowana | Reprezentacja |
| 3 | działania na liczbach zmiennoprzecinkowych | Reprezentacja |
| 3 | pierwiastki równania kwadratowego algorytmem stabilnym i niestabilnym | **Błędy** |
| 3 | wartość wielomianu naiwnie i schematem Hornera (implementacja) | **Wielomian** |
| 3 | bisekcją miejsce zerowe funkcji w przedziale | **Metody** |
| 3 | pierwiastek kwadratowy bisekcją i Newtonem–Raphsonem, porównanie | **Metody** |
| 3 | samodzielnie typowe zadania z działu | **WUZ** |
| 4 | reprezentacja liczby w pojedynczej i podwójnej precyzji | Reprezentacja |
| 4 | świadomie `float`, `decimal` / `fractions` | Reprezentacja |
| 4 | optymalizuje programy: algorytmy stabilne, unikanie błędów | **Błędy** |
| 4 | Horner do zamiany z systemu o podstawie p i do szybkiego potęgowania | **Wielomian** |
| 4 | implementuje: miejsca zerowe i √ bisekcją, √ Newtonem–Raphsonem | **Metody** |
| 4 | implementuje fraktale danego stopnia (turtle lub JS) | **Fraktale** |
| 4 | poznane algorytmy w zadaniach o zmienionych warunkach | **WUZ** (w każdym temacie ćwiczenie „zmienione warunki”) |
| 5 | interpretuje wpływ typów na wyniki | **Błędy** |
| 5 | IFS do tworzenia fraktali w arkuszu kalkulacyjnym | **Fraktale** |
| 5 | dobiera metodę do problemu i uzasadnia wybór | **Metody** |
| 6 | zadania z trzema gwiazdkami z podręcznika | `zadania6` (Dział III) |
| 6 | zadania maturalne (rozszerzenie) z działu | `zadania6` (Dział III) |

## 2. Tematy

Konwencja testów w konsoli: `{"kod": "print(f(...))", "wynik": "...", "pokaz": "f(...)"}` — liczby
porównywane co do wartości, więc w testach zaokrąglaj (`round(…, 6)`) albo drukuj wartość logiczną.
Szkielet z `# TODO` nie może przechodzić testów. Materiały nauczyciela (rozwiązania, scenariusze)
→ `../_materialy-nauczycielskie/3TT/`, nigdy do repozytorium.
Limit czasu programu w konsoli: 10 s (`LIMIT_S`).

### 2.1 Błędy w obliczeniach (2 h) — `bledy-w-obliczeniach`

Podstawa: I.1; I.3; RI.2; RI.5; RI.9; RI.10; II.1; RII.2.

Materiały nauczyciela (`../_materialy-nauczycielskie/3TT/`): `Scenariusz-cyklu-bledy-w-obliczeniach-3TT.docx`,
`bledy-w-obliczeniach-rozwiazanie-3tt.py`.

**Godziny.**
1. Błąd bezwzględny i względny; źródła błędów: reprezentacji (0,1), zaokrąglenia, obcięcia (urwany szereg),
   przybliżenia (wynik metody przybliżonej); utrata cyfr znaczących przy odejmowaniu bliskich liczb.
2. Algorytm stabilny vs niestabilny: x² + bx + c dla dużego |b| (wzór klasyczny vs wzory Viète’a),
   wariancja „wzorem skróconym” vs dwuprzebiegowo; wpływ typu (`float` / `Decimal` / `Fraction`) na wynik.

**Rozgrzewka (pomysły).** „Ile wypisze `0.1 + 0.2 == 0.3`?” — z Reprezentacji, teraz pytanie „o ile się
różni?” (wstęp do błędu bezwzględnego). `(1e16 + 1) - 1e16` — ile bitów mantysy ma double? Dział II:
Dijkstra z wagami `0.1 + 0.2` i `0.3` — czy na pewno wybierze „równie krótką” drogę?

**Przewiduj.** `(1e16 + 1) - 1e16`; `sum([0.1] * 10)`; pierwiastki x² + 10⁸x + 1 wzorem klasycznym.

**Ćwiczenia w konsoli.**
| # | Poziom | Funkcja | Przykładowe testy |
| --- | :---: | --- | --- |
| 1 | 2–3 | `bledy(dokladna, przyblizona)` → (bezwzględny, względny) | `bledy(2, 1.9)` → (0.1, 0.05) po `round(…, 6)` |
| 2 | 3 | `pierwiastki_klasyczne(a, b, c)`, `pierwiastki_stabilne(a, b, c)` | mniejszy co do modułu pierwiastek z `(1, 1e8, 1)`: stabilny `-1e-08`, test `round(x * 1e8, 6)` → `-1.0` |
| 3 | 4 | `e_z_szeregu(eps)` → (przybliżenie, liczba wyrazów) — błąd obcięcia | liczba wyrazów deterministyczna (warunek stopu podany w poleceniu) |
| 4 | 5 | `wariancja_stabilna(dane)` + w karcie: dlaczego wzór skrócony zawodzi. W poleceniu wprost: **wariancja populacji (dzielenie przez n)** | `[1e9+4, 1e9+7, 1e9+13, 1e9+16]` → `22.5` |

**Karta pracy** (pola, `poziom`):
- z1 Pojęcia (ocena 2): `z1_bezwzgledny`, `z1_wzgledny`, `z1_rodzaje` (tabela: rodzaj błędu → przykład), `z1_stabilny`
- z2 Liczę błędy (ocena 3): `z2_blad_abs`, `z2_blad_wzgl` (dla podanych liczb)
- z3 Równanie kwadratowe (ocena 3): `z3_klasyczny`, `z3_stabilny`, `z3_dlaczego`
- z4 Poprawiam program (ocena 4): `z4_kod`, `z4_co_zmienilem`
- z5 Typ ma znaczenie (ocena 5): `z5_float`, `z5_decimal`, `z5_wniosek`

### 2.2 Obliczanie wartości wielomianu (2 h) — `wartosc-wielomianu`

Podstawa: I.1; I.3; RI.2; RI.3; RI.4; RI.5; RI.6; RI.10; II.1; RII.2.

Materiały nauczyciela (`../_materialy-nauczycielskie/3TT/`): `Scenariusz-cyklu-wartosc-wielomianu-3TT.docx`,
`wartosc-wielomianu-rozwiazanie-3tt.py`.

**Godziny.**
1. Algorytm naiwny (liczba mnożeń ~n²/2) vs schemat Hornera (n mnożeń); Horner ręcznie w tabelce;
   implementacja obu i licznik mnożeń.
2. Horner w zastosowaniach: zamiana liczby z systemu o podstawie p na dziesiętny; szybkie potęgowanie
   (bity wykładnika jako „współczynniki”); dzielenie wielomianu przez (x − c).

**Rozgrzewka.** Zamień 1011₂ i 2F₁₆ na dziesiętny (1TT „Zamiana systemów”) — ile mnożeń zrobiłeś?
Z Reprezentacji: mantysa jako suma potęg dwójki. Dział II: zapisz 2x³ − 6x² + 2x − 1 w ONP
w wersji naiwnej i „zagnieżdżonej” — który zapis ma mniej operatorów?

**Przewiduj.** Ile mnożeń dla stopnia 10 naiwnie, a ile Hornerem? Wynik `horner([1, 0, 0], 5)`.

**Ćwiczenia** (współczynniki od najwyższej potęgi):
| # | Poziom | Funkcja | Przykładowe testy |
| --- | :---: | --- | --- |
| 1 | 3 | `wartosc_naiwnie(wsp, x)` | `([2, -6, 2, -1], 3)` → `5` |
| 2 | 3 | `horner(wsp, x)` | jw. → `5`; `([1, 0, 0], 5)` → `25` |
| 3 | 4 | `na_dziesietny(napis, podstawa)` | `("1011", 2)` → 11; `("FF", 16)` → 255; `("777", 8)` → 511 |
| 4 | 4 | `potega(a, n)` → (wynik, liczba mnożeń) | `potega(3, 13)[0]` → 1594323 |
| 5 | 5 | `podziel(wsp, c)` → (iloraz, reszta) | `([1, -6, 11, -6], 1)` → `([1, -5, 6], 0)` |

**Karta pracy:** z1 Pojęcia (2): `z1_horner`, `z1_postac_zagniezdzona`; z2 Tabelka Hornera (3):
`z2_tabela`, `z2_wynik`; z3 Porównanie (3): `z3_mnozenia_naiwnie`, `z3_mnozenia_horner`;
z4 Zamiana systemów i potęgowanie (4): `z4_system`, `z4_potega`; z5 Dzielenie przez (x − c) (5):
`z5_iloraz`, `z5_czy_pierwiastek`.

### 2.3 Metody obliczeń przybliżonych (6 h) — `metody-przyblizone`

Podstawa: I.1; I.3; RI.1; RI.2; RI.3; RI.4; RI.5; RI.6; RI.10; II.1; RII.2; RI+II.1f; RI+II.1g; RI+II.3a.

Materiały nauczyciela (`../_materialy-nauczycielskie/3TT/`): `Scenariusz-cyklu-metody-przyblizone-3TT.docx`,
`metody-przyblizone-rozwiazanie-3tt.py`.

**Godziny.**
1. Idea metod przybliżonych: dokładność ε, warunek stopu, błąd przybliżenia (nawiązanie do tematu Błędy);
   zmiana znaku na końcach przedziału ⇒ miejsce zerowe (funkcja ciągła). Bisekcja „na kartce”.
2. Bisekcja w Pythonie: miejsce zerowe f w [a, b]; porównanie z przeszukiwaniem liniowym z krokiem h
   (RI+II.3a) i z wyszukiwaniem binarnym w liście.
3. Pierwiastek kwadratowy bisekcją (f(x) = x² − a na [0, max(1, a)]); liczba kroków ≈ log₂((b − a)/ε).
4. Metoda Newtona–Raphsona (stycznych); dla √a — wzór Herona. Porównanie liczby kroków z bisekcją.
5. Newton dla dowolnej f; kiedy zawodzi (f′ ≈ 0, rozbieżność); dobór metody i uzasadnienie (ocena 5).
6. Zadania o zmienionych warunkach (pierwiastek sześcienny, cos x = x), karta pracy, „Sprawdź się”.

**Rozgrzewka.** Gra „zgadnij liczbę od 1 do 1000” — ile pytań wystarczy? (wyszukiwanie binarne).
Z Reprezentacji: czy bisekcja z ε = 1e-20 dla √2 kiedykolwiek się zatrzyma? (skończona precyzja).
Dział II: bisekcja jak przeszukiwanie, które za każdym razem odcina połowę grafu stanów.

**Przewiduj.** Ile kroków bisekcji na [1, 2] dla ε = 0,001? Co wypisze Newton dla √2 po 3 krokach z x₀ = 1?

**Ćwiczenia:**
| # | Poziom | Funkcja | Przykładowe testy |
| --- | :---: | --- | --- |
| 1 | 3 | `bisekcja(f, a, b, eps)` | `x³ − x − 2` na [1, 2] → `round(…, 4)` = 1.5214 |
| 2 | 3 | `pierwiastek_bisekcja(a, eps)` | `(2, 1e-9)` → 1.414214; `(0.25, 1e-9)` → 0.5 (pułapka: a < 1) |
| 3 | 4 | `pierwiastek_newton(a, eps)` → (x, kroki) | wartość jw.; `kroki_newton < kroki_bisekcja` → `True` |
| 4 | 4 | zmienione warunki: `pierwiastek3(a, eps)` (Newton) albo zero `cos x − x` | `pierwiastek3(27, 1e-12)` → 3.0 |
| 5 | 5 | `newton(f, df, x0, eps, maks)` → x albo `None`, gdy rozbieżny | `atan`, x₀ = 1.5 → `None`; x₀ = 0.5 → `0.0` |

**Karta pracy:** z1 Pojęcia (2): `z1_metoda_przyblizona`, `z1_warunek_stopu`; z2 Bisekcja ręcznie (3):
`z2_tabela` (a, b, środek, znak), `z2_wynik`; z3 √ dwiema metodami (3): `z3_bisekcja_kroki`,
`z3_newton_kroki`, `z3_porownanie`; z4 Kod (4): `z4_kod`; z5 Dobór metody (5): `z5_sytuacja`, `z5_wybor`,
`z5_uzasadnienie`.

### 2.4 Fraktale (6 h) — `fraktale`

Podstawa: I.1; I.3; RI.1; RI.2; RI.3; RI.4; RI.5; RI.6; RI.10; II.1; RII.2; RI+II.1j; RI+II.3b.

Materiały nauczyciela (`../_materialy-nauczycielskie/3TT/`): `Scenariusz-cyklu-fraktale-3TT.docx`,
`fraktale-rozwiazanie-3tt.py`.

**Godziny.**
1. Czym jest fraktal: samopodobieństwo, stopień (poziom) fraktala; fraktale w przyrodzie (paproć,
   kalafior romanesco, linia brzegowa, płuca, błyskawica). Zbiór Cantora tekstowo — działa w konsoli już dziś.
2. Rekurencja i rysowanie: drzewo binarne (`turtle` w konsoli — p. 4).
3. Krzywa i płatek Kocha: rekurencja; liczba boków 3·4ⁿ, obwód rośnie jak (4/3)ⁿ.
4. Dywan i trójkąt Sierpińskiego: rysunek oraz wersja tekstowa; liczba kwadratów 8ⁿ.
5. IFS w arkuszu kalkulacyjnym (ocena 5): „gra w chaos” — trójkąt Sierpińskiego, paproć Barnsleya;
   `LOS()`, wybór przekształcenia, wykres punktowy. Ta sama idea w Pythonie (punkty na płótnie).
6. Fraktal o zmienionych warunkach (np. drzewo trójdzielne, „krzywa Kocha kwadratowa”), karta, quiz.

**Rozgrzewka.** Dział II: labirynt z nawrotami i stos wywołań — co robi funkcja, która woła samą siebie?
Szybkie potęgowanie rekurencyjnie z tematu „Wielomian” (RI+II.3b wymienia potęgowanie obok fraktali).
Z Reprezentacji: czy obwód płatka Kocha stopnia 60 policzysz w `float` dokładnie?

**Przewiduj.** Ile odcinków ma drzewo binarne stopnia 4? Ile `#` ma dywan Sierpińskiego stopnia 2?

**Ćwiczenia:**
| # | Poziom | Funkcja | Przykładowe testy | Wymaga rysowania |
| --- | :---: | --- | --- | :---: |
| 1 | 2–3 | `cantor(n)` → lista wierszy | `cantor(1)` → `["###", "# #"]` | nie |
| 2 | 3 | `boki_kocha(n)`, `obwod_kocha(n, a)` | `boki_kocha(3)` → 192 | nie |
| 3 | 4 | `drzewo(n, d)` (turtle) | liczba odcinków dla n = 4 → 15 | tak |
| 4 | 4 | `koch(n, d)` (turtle) | liczba odcinków dla n = 3 → 64 | tak |
| 5 | 4 | `dywan(n)` tekstowo | `dywan(1)` → `["###", "# #", "###"]`; `#` dla n = 2 → 64 | nie |
| 6 | 5 | `ifs_krok(punkt, nr)` + gra w chaos | wynik jednego przekształcenia dla podanego punktu | opcjonalnie |

**Karta pracy:** z1 Pojęcia (2): `z1_fraktal`, `z1_przyroda`, `z1_jak_powstaje` (tabela 4 fraktali);
z2 Liczę (3): `z2_cantor_odcinki`, `z2_koch_boki`; z3 Rekurencja (4): `z3_warunek_konca`, `z3_kod`;
z4 Zmienione warunki (4): `z4_opis`, `z4_kod`; z5 IFS w arkuszu (5): `z5_przeksztalcenia`, `z5_formuly`,
`z5_zrzut` (pole typu „zrzut” — zrzut arkusza z fraktalem IFS), `z5_wnioski`.

### 2.5 Wiesz, umiesz, zdasz — podsumowanie działu III (2 h) — `wiesz-umiesz-zdasz-3`

Wzór: `docs/klasa-3/wiesz-umiesz-zdasz-2.md` (sekcje: Jak wygląda sprawdzian, Plik startowy, Jak liczy się
ocena, Zakres na oceny, Powtórka w pigułce, Najczęstsze błędy, Zadania powtórkowe, Sprawdź się, Lista kontrolna).
1. h: powtórka — pigułka (Reprezentacja, Błędy, Horner, Bisekcja/Newton, Fraktale), zadania powtórkowe
   „zmienione warunki” (wymaganie 4), quiz.
2. h: sprawdzian na stronie sprawdzianów; plik startowy `docs/pliki/dzial3-start.py` z nazwami funkcji
   z lekcji.

**Zakres tej serii sesji: tylko strona `wiesz-umiesz-zdasz-3.md` i plik startowy `dzial3-start.py`.**
Arkusza ani klucza pracy klasowej nie robić.
Scenariusz (`../_materialy-nauczycielskie/3TT/Scenariusz-cyklu-wiesz-umiesz-zdasz-3-3TT.docx`)
i rozwiązania (`wiesz-umiesz-zdasz-3-rozwiazanie-3tt.py`, do zadań powtórkowych) — jak przy innych tematach.
Do zrobienia przy okazji: klucz `"Dział III. Algorytmy numeryczne"` w `narzedzia/zadania6.json`
(dziś są tam dla 3TT tylko Działy II i IV) — zadania na 6: zadania maturalne (Horner, bisekcja, fraktale).

## 3. Podstawa programowa — algorytmy obowiązkowe

Brzmienie z ZPE, „I + II. Zakres rozszerzony”, pkt 1 (algorytmy) i 3 (metody i techniki):

| Kod | Brzmienie | Temat | Co musi się pojawić |
| --- | --- | --- | --- |
| RI+II.1f | wyznaczania miejsc zerowych funkcji metodą połowienia | Metody | bisekcja dla dowolnej funkcji ciągłej w [a, b] — implementacja |
| RI+II.1g | obliczania przybliżonej wartości pierwiastka kwadratowego | Metody | √a: bisekcja **i** Newton–Raphson (Heron) — wymagania (3, 4) chcą obu i porównania |
| RI+II.3a | wyszukiwanie elementów liniowe i przez połowienie (do znajdowania elementów w zbiorze, sortowania przez wstawianie, przybliżonego rozwiązywania równań) | Metody | porównanie przeszukiwania liniowego (krok h) z połowieniem przy rozwiązywaniu równań; liczba kroków |
| RI+II.1j | rekurencyjnego tworzenia fraktali | Fraktale | implementacje **rekurencyjne**: zbiór Cantora, drzewo binarne, krzywa/płatek Kocha, dywan Sierpińskiego |
| RI+II.3b | rekurencję (do generowania ciągów liczb, potęgowania, sortowania liczb, generowania fraktali) | Fraktale | jawne omówienie rekurencji: warunek końca, stopień = głębokość, drzewo wywołań; porównanie z iteracją |

IFS w arkuszu (ocena 5) i Newton dla dowolnej funkcji nie wynikają z tych kodów, tylko z wymagań szkoły.

## 4. Rysowanie w konsoli Pyodide

**Stan:** konsola (`python-konsola.js` + `python-worker.mjs`) uruchamia Pythona w Web Workerze, który
odsyła tylko tekst (`out`, `err`, `koniec`). W `docs/assets/pyodide/` jest sam rdzeń Pyodide 314.0.7
(CPython 3.14.2) i `python_stdlib.zip` — bez pakietów (matplotlib, numpy). `turtle` ze stdlib wymaga
`tkinter`, którego w Pyodide nie ma. Wątek roboczy nie ma dostępu do DOM. Podgląd `html-podglad.js`
działa w ramce bez skryptów, więc rysowanie w JavaScripcie też odpada. **Dziś konsola nie rysuje.**
Fraktale tekstowe (Cantor, dywan Sierpińskiego ze znaków) działają bez zmian.

**Propozycja (nic nie instalujemy, ok. 100–150 wierszy własnego kodu):**
1. W `python-worker.mjs` (PRELUDIUM) własny moduł `turtle` w `sys.modules` — podzbiór API zgodny ze
   stdlib: `forward/fd, back, left/lt, right/rt, penup, pendown, goto, setheading, pencolor, dot,
   speed, hideturtle, done` (ostatnie trzy nic nie robią) + klasa `Turtle`. Zapisuje odcinki do listy
   zamiast rysować. Ten sam kod ucznia działa w Thonnym/IDLE ze zwykłym `turtle`.
   Funkcja pomocnicza `turtle.liczba_odcinkow()` — do testów („Sprawdź”).
2. Po zakończeniu programu worker wysyła `{typ: "rysunek", odcinki: [...], punkty: [...]}`
   (limit np. 50 000 elementów, po nim komunikat).
3. `python-konsola.js` po takim komunikacie dokłada pod wynikiem `<canvas>` (skalowanie do ramki
   z obrysu rysunku, kolory z motywu), opcjonalnie przycisk „Zapisz PNG”. Bez rysunku — nic się nie zmienia.
4. Styl płótna w `extra.css`; opis w AGENTS.md, sekcja 6 „Konsola Pythona”.
5. Sprawdzenie: drzewo binarne stopnia 8, Koch stopnia 5 (3072 odcinki) w limicie 10 s;
   `navigation.instant`; tryb ciemny; wydruk.

Odrzucone: matplotlib z pakietów Pyodide (kilkadziesiąt MB do `assets/`, długie ładowanie, wynik jako
obrazek); rysowanie w JS w `html-podglad` (ramka bez skryptów, a temat wymaga Pythona w konsoli).

## Do sprawdzenia

- Wiersz „Obliczanie wartości wielomianu” w tabeli wymagań nie ma kodów **RI+II.1h** (Horner)
  ani **RI+II.1i** (szybkie potęgowanie), choć wymagania na 2–4 je obejmują — rozjazd z dokumentem
  `docs/pliki/wymagania-edukacyjne-*.docx`; nie zmieniam bez polecenia.
- Wymaganie 5 „IFS w arkuszu kalkulacyjnym” — czy potrzebny szkielet arkusza (.xlsx w `docs/pliki/`)?
- Lista kodów z ZPE pochodzi z wersji „rok szkolny 2025/2026”; porównać z tym, co jest w `.docx` wymagań.
- Wartości w testach (np. 1.5214, liczba wyrazów szeregu e) policzyć przy pisaniu tematu — w planie
  są przykładowe.
