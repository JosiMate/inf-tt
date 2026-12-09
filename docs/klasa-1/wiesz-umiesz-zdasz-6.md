# Wiesz, umiesz, zdasz — podsumowanie działu VI

!!! abstract "O tym sprawdzianie"

    **1 godzina lekcyjna** · Dział VI. Algorytmika i programowanie w języku
    Python · podstawa programowa **I.1, I.2a, I.2b, I.3, II.1**

    Termin: **poda nauczyciel** — co najmniej tydzień wcześniej, w dzienniku.
    Forma: **praca praktyczna przy komputerze** i obliczenia na kartce.

    Ta strona jest po to, żebyś wiedział dokładnie, czego się spodziewać —
    i żebyś miał materiał do powtórki w jednym miejscu, zamiast przeglądać
    osiem stron po kolei.

!!! success "Po tej powtórce potrafisz"

    1. zapisać specyfikację problemu i algorytm, dobrać dane testowe z przypadkami brzegowymi
    2. zamieniać liczby między systemami o podstawach 2–16 — na kartce i własnymi funkcjami
    3. liczyć pisemnie w systemie dwójkowym, szesnastkowym i ósemkowym, zapisywać liczby w kodzie U2
    4. sprawdzać, czy napis jest palindromem, a liczba — liczbą pierwszą
    5. liczyć NWD i NWW algorytmem Euklidesa i wykonywać działania na ułamkach
    6. szyfrować, odszyfrowywać i łamać szyfr Cezara oraz inne szyfry podstawieniowe

## Jak wygląda ten sprawdzian

| | |
| --- | --- |
| **Kiedy** | termin poda nauczyciel, cała lekcja |
| **Forma** | część na kartce (obliczenia, śledzenie algorytmu) i część przy komputerze (funkcje w Pythonie) |
| **Ile zadań** | pięć zadań oznaczonych poziomem wymagań |
| **Jak liczy się ocena** | **poziomami, nie punktami** — patrz niżej |
| **Co oddajesz** | kartkę oraz plik `nr<numer w dzienniku>-dzial6.py` przez **Zadania domowe w dzienniku VULCAN** |
| **Czego potrzebujesz** | Pythona (IDLE, Thonny albo okienko na stronie); kalkulator nie jest potrzebny |

---

## Jak liczy się ocena

| Poziom | Wymagania | Daje ocenę |
| :---: | --- | :---: |
| **K** | konieczne | 2 |
| **P** | podstawowe | 3 |
| **R** | rozszerzające | 4 |
| **D** | dopełniające | 5 |

---

## Powtórka w pigułce

### Od problemu do programu — [temat](od-problemu-do-programu.md)
- **Specyfikacja:** dane (z zakresem), wynik, związek między nimi. Przykłady z wynikami piszesz **przed** programem.
- **Testy brzegowe:** wartości po obu stronach każdej granicy warunku.
- **Python:** `int(input())`, `//` i `%`, `if`/`elif`/`else`, `for i in range(a, b)` (bez `b`), `while`.

### Systemy liczbowe — [temat](systemy-liczbowe.md) i [algorytmy zamiany](zamiana-systemow-liczbowych.md)
- **Na `n` bitach:** `2ⁿ` wartości, od 0 do `2ⁿ − 1`. Bajt = 8 bitów, 0–255.
- **Na dziesiętny — schemat Hornera:** `wynik = wynik · p + cyfra`, cyfry od lewej.
- **Z dziesiętnego — dzielenie z resztą:** `n % p` to cyfra, `n //= p`; reszty czytasz **od końca**.
- **2 ↔ 16 i 2 ↔ 8:** grupy po 4 i po 3 bity, **od prawej**.
- **Tekst:** ASCII (`A` = 65, `a` = 97), UTF-8 — polska litera zajmuje 2 bajty.

### Działania w innych systemach — [temat](dzialania-w-systemach-liczbowych.md)
- **Przeniesienie** przy sumie ≥ `p`, **pożyczka** warta `p`.
- **Przepełnienie:** na 8 bitach wynik to `(a + b) % 256`.
- **U2:** najstarszy bit ma wagę ujemną; `−x` = odwróć bity `x` i dodaj 1. Zakres na 8 bitach: −128 … 127.

### Napisy i liczby — [palindromy](palindromy.md), [liczby pierwsze](liczby-pierwsze.md), [Euklides](algorytm-euklidesa.md)
- **Palindrom:** porównuj `napis[i]` z `napis[n - 1 - i]` dla `i < n // 2`; `return True` **po** pętli.
- **Pierwsza:** `n < 2` → nie; dzielniki tylko dopóki `d * d <= n`.
- **Sito Eratostenesa:** wykreślaj wielokrotności `p` od `p · p`.
- **NWD:** `a, b = b, a % b`, aż `b == 0`. **NWW** = `a · b // NWD`.
- **Ułamki:** skracaj przez NWD, wspólny mianownik to NWW, minus w liczniku.

### Szyfry — [temat](szyfr-cezara.md)
- **Cezar:** `ALFABET[(ALFABET.index(znak) + k) % 26]`, znaki spoza alfabetu bez zmian; odszyfrowanie kluczem `−k`.
- **Łamanie:** atak siłowy (26 kluczy), analiza częstości dla każdego szyfru podstawieniowego.
- **Atbasz:** `i → 25 − i`. **Vigenère:** klucz zmienia się co literę według hasła.

---

## Sprawdź się

<div class="quiz" markdown="0">
<script type="application/json">
[
 {
  "pytanie": "Ile to jest 110101₂ w systemie dziesiętnym?",
  "odpowiedz": ["53"],
  "wyjasnienie": "Horner: 1 → 3 → 6 → 13 → 26 → 53. Albo wagi: 32 + 16 + 4 + 1 = 53."
 },
 {
  "pytanie": "Liczbę 2027 zapisano szesnastkowo. Jaki jest wynik?",
  "opcje": ["7EB", "BE7", "7E5", "3753"],
  "poprawna": 0,
  "wyjasnienie": "2027 = 126 · 16 + 11 (B), 126 = 7 · 16 + 14 (E), 7 = 0 · 16 + 7. Reszty od końca: 7EB. 3753 to zapis ósemkowy."
 },
 {
  "pytanie": "Ile wynosi 1111₂ + 1₂? Podaj wynik dwójkowo.",
  "odpowiedz": ["10000"],
  "wyjasnienie": "Przeniesienie wędruje przez wszystkie pozycje: 15 + 1 = 16 = 10000₂."
 },
 {
  "pytanie": "Jaką wartość ma ośmiobitowa liczba 11111110 w kodzie U2?",
  "opcje": ["254", "−2", "−126", "−1"],
  "poprawna": 1,
  "wyjasnienie": "−128 + 64 + 32 + 16 + 8 + 4 + 2 = −2. 254 to wartość tej samej liczby bez znaku."
 },
 {
  "pytanie": "Funkcja sprawdza dzielniki, dopóki d * d < n. Którą liczbę złożoną uzna za pierwszą?",
  "opcje": ["15", "35", "121", "100"],
  "poprawna": 2,
  "wyjasnienie": "121 = 11 · 11 — jedyny dzielnik to 11, a pętla kończy się, zanim go sprawdzi, bo 11 · 11 < 121 jest fałszem."
 },
 {
  "pytanie": "Ile wynosi NWD(1071, 462)?",
  "odpowiedz": ["21"],
  "wyjasnienie": "1071 % 462 = 147, 462 % 147 = 21, 147 % 21 = 0."
 },
 {
  "pytanie": "Ile to jest 1/6 + 1/10 w postaci nieskracalnej?",
  "opcje": ["2/16", "1/8", "4/15", "16/60"],
  "poprawna": 2,
  "wyjasnienie": "NWW(6, 10) = 30: 5/30 + 3/30 = 8/30 = 4/15. Dodawanie liczników i mianowników (2/16) to częsty błąd."
 },
 {
  "pytanie": "Odszyfruj szyfr Cezara z kluczem 3: FHCDU.",
  "odpowiedz": ["CEZAR"],
  "wyjasnienie": "Każdą literę przesuwamy o 3 wstecz: F → C, H → E, C → Z (zawinięcie), D → A, U → R."
 },
 {
  "pytanie": "Który napis jest palindromem po pominięciu wielkości liter i spacji?",
  "opcje": ["Ala ma kota", "Kobyła ma mały bok", "Kajakarz", "Potop wodny"],
  "poprawna": 1,
  "wyjasnienie": "kobyłamamałybok czyta się tak samo od końca. Kajakarz zaczyna się palindromem kajak, ale cały nim nie jest."
 }
]
</script>
</div>

---

## Lista kontrolna przed sprawdzianem

- [ ] Zapisuję specyfikację i dobieram testy brzegowe
- [ ] Zamieniam liczby schematem Hornera i dzieleniem z resztą — na kartce, bez kalkulatora
- [ ] Zamieniam 2 ↔ 8 ↔ 16 przez grupowanie bitów
- [ ] Dodaję i odejmuję pisemnie w systemie dwójkowym i szesnastkowym
- [ ] Zapisuję i odczytuję liczby w kodzie U2 na 8 bitach
- [ ] Piszę bez zaglądania funkcje: palindrom, liczba pierwsza, NWD
- [ ] Skracam, dodaję i mnożę ułamki za pomocą NWD i NWW
- [ ] Szyfruję i łamię szyfr Cezara, wyjaśniam analizę częstości

---

*Zakres odpowiada tematom działu VI. Termin sprawdzianu zostanie podany
w dzienniku.*
