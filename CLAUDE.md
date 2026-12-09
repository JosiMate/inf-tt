# CLAUDE.md — inf-tt

Instrukcja dla Claude Code. Krótka z założenia: ładuje się do każdej sesji.

Informatyka, zakres rozszerzony: klasa **1TT** (`docs/klasa-1/`) i **3TT** (`docs/klasa-3/` — algorytmy w Pythonie, Pyodide). MkDocs Material na GitHub Pages (`josimate.github.io/inf-tt/`). `README.md` jest nieaktualny — kieruj się tym plikiem i AGENTS.md.

## Zasady — obowiązują zawsze

1. **Commit i push robi Józef.** Nie uruchamiaj `git add`, `git commit`, `git push`
   (są zablokowane w `.claude/settings.json`). Na koniec podaj listę zmienionych plików.
2. **Repozytorium jest publiczne.** Klucze, rozwiązania, scenariusze i prawdziwe arkusze
   sprawdzianów trafiają tylko do `../_materialy-nauczycielskie/1TT` (klasa-1) albo `/3TT` (klasa-3), nigdy tutaj.
3. **Nie zmieniaj** `id` pól w kartach pracy, `data-karta`, `id` pytań w bankach ani tekstu
   wierszy w spisach tematów — przeglądarki uczniów trzymają pod nimi postęp.
4. Pliki UTF-8, końce linii pilnuje `.gitattributes`. Zmieniaj fragmenty (Edit), nie
   przepisuj całych plików — w diffie mają być tylko twoje zmiany.
5. **Nie zmyślaj faktów.** Liczby, wersje, nazwy opcji — z repozytorium, z uruchomienia
   albo z pewnego źródła; niepewne wypisz na końcu jako „Do sprawdzenia”.
6. Język: polski, do ucznia per „ty”; polskie cudzysłowy „…”.

## Oszczędzanie tokenów — jak pracować

- **Nie czytaj `AGENTS.md` w całości.** To pełna instrukcja dla agenta Jules (569 wierszy).
  Znajdź potrzebną sekcję (`grep -n "^## \|^### " AGENTS.md`) i czytaj ją fragmentem
  (Read z `offset`/`limit`). Spis sekcji jest niżej.
- **Jeden wzorzec, nie kilka.** Przed pisaniem tematu przeczytaj tylko wzorzec wskazany niżej;
  strony tematów mają po 300–650 wierszy, więc i je czytaj fragmentami.
- **Szukaj, zamiast czytać:** Grep/Glob po nazwie, nagłówku, `data-karta`, id pola.
- **Nie otwieraj** plików binarnych ani bibliotek — lista w „Mapie repo”; Read jest dla nich
  zablokowany w `.claude/settings.json`.
- **Sprawdzaj cicho:** `mkdocs build --strict -q` (drukuje tylko ostrzeżenia), raz na końcu;
  JSON przez `python -m json.tool plik.json > /dev/null`. Nie uruchamiaj `mkdocs serve`.
- **Mała zmiana** (literówka, jedna ramka, jedno pytanie) — zrób od razu, bez planu,
  bez podagentów. **Duże zadanie** (nowy temat, dostosowanie do standardu) — najpierw plan
  w 5–8 punktach, potem praca bez przerywania pytaniami o drobiazgi.
- **Krótkie odpowiedzi:** na końcu tylko — co zrobione (2–4 zdania), lista plików do commita,
  „Do sprawdzenia”. Bez streszczania kodu i bez powtarzania treści plików.
- Jedno zadanie = jedna sesja. Po skończeniu Józef robi `/clear`.

## Mapa repo

| Gdzie | Co |
| --- | --- |
| `docs/klasa-N/*.md` | strony tematów; spis i nawigacja: `index.md`, `.nav.yml` |
| `docs/assets/karty/<plik>.json` | karty pracy |
| `docs/assets/egzamin/pytania.json` | bank pytań (sprawdza `narzedzia/sprawdz_pytania.py`) |
| `docs/pliki/` | szkielety ćwiczeń .py do pobrania |
| `narzedzia/` | `sprawdz_pytania.py`, `zadania6.py` (+ `zadania6.json`), `prompty/` |
| **nie czytaj** | `docs/assets/pyodide/`, `docs/assets/js/docx.umd.js`, `Claude outputs/`, `qr/`, `site/` |

## Wymagania edukacyjne — punkt wyjścia każdego tematu

Temat wynika z wymagań na oceny, nie odwrotnie. Zanim cokolwiek napiszesz:

1. **Znajdź wymagania tematu.** Wymagania edukacyjne to zawsze pierwszy temat serwisu (`wymagania-i-bhp.md`) — szczegóły niżej. Czytaj tylko blok jego działu, nie całą stronę.
2. **„O tym temacie”:** godziny, dział i zapisy podstawy programowej przepisz z tabeli działu — kodów nie wymyślaj.
3. **Kryteria sukcesu** (1. osoba) = wymagania na 2–5 dotyczące tego tematu, przełożone na język ucznia. Każde takie wymaganie ma pokrycie w ćwiczeniu, „Przewiduj” albo polu karty pracy.
4. **Stopniowanie ćwiczeń jak w wymaganiach:** konieczne/podstawowe (2–3) → z podpowiedziami (4) → samodzielne, problemowe (5). Wymagania na 6 realizują zadania działowe (`zadania6`), nie temat.
5. **Karta pracy:** pole `poziom` = poziom wymagań, który to pole sprawdza.
6. Wymagań **nie zmieniaj** bez polecenia (strona musi zgadzać się z dokumentem `docs/pliki/wymagania-edukacyjne-*.docx`). Rozjazd temat ↔ wymagania wpisz do „Do sprawdzenia”.

**Gdzie:** `docs/klasa-1/wymagania-i-bhp.md` (1TT) i `docs/klasa-3/wymagania-i-bhp.md` (3TT), sekcja „Wymagania na poszczególne oceny” — blok `??? abstract "Dział …"` z tabelą *Temat | Godz. | Zapisy podstawy programowej* i listami ocen 2–6. Szukaj: `grep -n "Dział \|<tytuł tematu>" docs/klasa-N/wymagania-i-bhp.md`, potem Read z offset/limit.

## Wzorzec do naśladowania

- programowanie: `docs/klasa-3/wyszukiwanie-wzorca.md` + karta `docs/assets/karty/wyszukiwanie-wzorca.json`
- bez programowania (1TT): `docs/klasa-1/e-zasoby.md` (układ treści; kryteria jak we wzorcu wyżej)

## Spis AGENTS.md — czytaj tylko potrzebną sekcję

1 Co to jest · 2 Zasady · 3 Język i styl · 4 Budowa repo i dodawanie tematu · 5 Standard tematu · 6 Widżety (konsola Pythona, labirynt, graf, lista kontrolna, tematy bez programowania, quiz, slajdy, tablica, karta) · 7 Czego nie ruszać · 8 Zanim oddasz

Standard tematu (rozgrzewka, kryteria sukcesu, „Przewiduj”, trzy podpowiedzi, quiz, karta pracy) jest w sekcji 5; składnia widżetów w sekcji 6.

## Sprawdzenie przed oddaniem

```bash
mkdocs build --strict -q
python narzedzia/sprawdz_pytania.py
```
Ćwiczenia z konsolą: szkielet z `# TODO` nie może przechodzić testów, rozwiązanie (lokalne, niecommitowane) przechodzi wszystkie. Podgląd HTML w treści: kod w `<textarea hidden data-jezyk>`, nie w `<script>` (psuje się przy `navigation.instant`).

## Materiały nauczyciela (poza repozytorium)

`../_materialy-nauczycielskie/` — scenariusze lekcji w Wordzie
(`narzedzia/scenariusze/scen_lib.py` + `wzor-scenariusza.docx`, uruchamianie `python scenariusz_….py`),
klucze do kart (`<klasa>/klucze/*.json`, sprawdzanie `python narzedzia/sprawdz_klucz.py`),
generatory plików do ćwiczeń. Scenariusz robisz tylko na wyraźne polecenie.
