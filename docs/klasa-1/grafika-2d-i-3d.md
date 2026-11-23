# Grafika 2D i 3D

!!! abstract "O tym temacie"

    **4 godziny lekcyjne** · Dział IV. Strony WWW i grafika komputerowa
    · podstawa programowa **II.3a**, **II.3f**

    Zdjęcie z telefonu, logo szkoły na stronie, ulotka z drukarni i model
    domu w programie dla architekta to cztery różne rodzaje grafiki —
    i każdy przygotowuje się inaczej. Na tych lekcjach dowiesz się, z czego
    zbudowany jest obraz w komputerze, jak zapisuje się kolory, który format
    pliku wybrać, a potem poprawisz zdjęcie w **GIMP**, narysujesz logo
    w **Inkscape** i zbudujesz scenę w **Blenderze**. Wszystkie trzy
    programy są bezpłatne i działają na Windowsie i Linuksie.

    ??? abstract "Plan czterech lekcji"

        | Lekcja | Sekcje strony | Ćwiczenia | Zadania karty |
        | :---: | --- | --- | --- |
        | 1 | 1–4: piksele, wektory, barwy, formaty plików | 1 | 1 (format) |
        | 2 | 5: edycja zdjęć, warstwy i maski | 2 | 1 |
        | 3 | 6: rysowanie wektorowe, krzywe Béziera | 3 | 2 |
        | 4 | 7: grafika 3D, render | 4 | 3 |

??? rozgrzewka "Na rozgrzewkę — 3 minuty, bez zaglądania"

    Odpowiedz w zeszycie, zanim zaczniesz nowy temat. Odpowiedzi rozwiń
    dopiero wtedy, gdy wszyscy skończą — nie liczą się do oceny.

    1. **Z poprzedniej lekcji.** W arkuszu stylów jest reguła `h1 { color: #ff0000; }`. Jakiego koloru będzie nagłówek?
    2. **Sprzed kilku tygodni.** Zaszyfruj szyfrem Cezara z kluczem 3 słowo `ZOO`.
    3. **Z dawniejszych tematów.** Ile bitów ma adres IPv4 i ile to bajtów?

    ??? success "Odpowiedzi"

        1. Czerwony. `ff` to największa wartość składowej czerwonej, a zielona i niebieska są równe `00`. Dziś zobaczysz, skąd biorą się te liczby.
        2. `CRR` — po `Z` wracamy na początek alfabetu.
        3. 32 bity, czyli 4 bajty. Dziś policzysz, ile bajtów zajmuje jeden piksel zdjęcia i całe zdjęcie.

!!! success "Kryteria sukcesu — sprawdź się na koniec tematu"

    Po tym temacie:

    1. Odróżnię grafikę rastrową od wektorowej i policzę, ile miejsca zajmuje nieskompresowany obraz.
    2. Zapiszę kolor w modelu RGB i szesnastkowo oraz powiem, kiedy plik przygotowuje się w CMYK.
    3. Dobiorę format pliku (JPEG, PNG, WebP, SVG) do przeznaczenia grafiki i uzasadnię wybór.
    4. Wykadruję, przeskaluję i poprawię zdjęcie w programie do grafiki rastrowej.
    5. :material-plus-circle: Połączę dwa zdjęcia maską warstwy i obrysuję krzywymi Béziera przedmiot ze swojego zdjęcia.
    6. Zbuduję prostą scenę 3D z brył, ustawię światło i kamerę i wyrenderuję ją do pliku PNG.
    7. :material-plus-circle: Utworzę bryłę obrotową, a :material-star: z brył i modyfikatorów zbuduję model budynku.

!!! tip "Przykłady zmienisz na tej stronie"

    Pod niektórymi przykładami są okienka z kodem i podglądem — takie same jak
    w temacie o stronach internetowych. Zmień liczbę albo kolor w kodzie,
    a podgląd odświeży się sam. **Zanim zmienisz, przewiduj**, co zobaczysz.

## Jak czytać tę stronę

| Oznaczenie | Co znaczy |
| --- | --- |
| bez oznaczenia | wymagania konieczne i podstawowe — na ocenę 2 i 3 |
| :material-plus-circle: **rozszerzenie** | wymagania rozszerzające — na ocenę 4 |
| :material-star: **dopełnienie** | wymagania dopełniające — na ocenę 5 |

---

## 1. Grafika rastrowa — obraz z pikseli

Zdjęcie z telefonu to **siatka pikseli** (punktów), a każdy piksel ma jeden
kolor. Taka grafika to **grafika rastrowa** (bitmapa). Im więcej pikseli,
tym więcej szczegółów — ale i większy plik.

| Pojęcie | Co znaczy | Przykład |
| --- | --- | --- |
| **rozdzielczość** | liczba pikseli w poziomie × w pionie | 1920 × 1080 (Full HD) |
| **głębia koloru** | ile bitów opisuje kolor jednego piksela | 24 bity = 3 bajty (po 8 bitów na R, G i B) |
| **liczba kolorów** | ile różnych kolorów zapisze piksel | 2^24 = 16 777 216 |
| **DPI** (punkty na cal) | ile pikseli przypada na cal (2,54 cm) **wydruku** | 300 DPI — typowa jakość druku |

Rozmiar obrazu bez kompresji liczysz tak: **szerokość × wysokość × bajty na
piksel**. Zdjęcie Full HD w 24 bitach zajmuje
1920 · 1080 · 3 = 6 220 800 B, czyli około **6 MB**. Pliki JPEG czy PNG są
mniejsze, bo są **skompresowane** (sekcja 4).

Powiększona grafika rastrowa traci ostrość: program nie ma nowych szczegółów,
więc rozciąga istniejące piksele i na krawędziach widać „schodki”
(**pikselizację**). Dlatego zdjęcie robi się od razu w takiej rozdzielczości,
jakiej potrzebujesz, a zmniejszać można bez obaw.

!!! example "Przewiduj"

    Zdjęcie ma 4000 × 3000 pikseli. Drukarnia drukuje w 300 DPI. Jak duży
    wyjdzie wydruk w pełnej jakości?

    ??? success "Przewiduj, potem sprawdź wynik"

        4000 : 300 ≈ 13,33 cala, a 3000 : 300 = 10 cali. Cal to 2,54 cm,
        więc wydruk ma około **33,9 × 25,4 cm** — mniej więcej format A4
        z marginesem. Większy wydruk wymaga zdjęcia z większą liczbą
        pikseli albo pogodzenia się z niższą jakością.

---

## 2. Grafika wektorowa — obraz jako opis

Logo, ikona, plan budynku, wykres — tu zamiast pikseli zapisuje się
**opis kształtów**: „koło o środku tu i promieniu tyle, wypełnione na
pomarańczowo”. To **grafika wektorowa**. Komputer rysuje ją od nowa przy
każdym powiększeniu, więc krawędzie są zawsze ostre, a plik jest mały.

| Cecha | Grafika rastrowa | Grafika wektorowa |
| --- | --- | --- |
| z czego się składa | piksele | obiekty: linie, krzywe, figury, tekst |
| powiększenie | traci jakość (pikselizacja) | bez utraty jakości |
| do czego | zdjęcia, obrazy o płynnych przejściach barw | logo, ikony, schematy, napisy, rysunek techniczny |
| programy | GIMP, Photoshop, Photopea (w przeglądarce) | Inkscape, Illustrator, CorelDRAW |
| typowe formaty | JPEG, PNG, GIF, WebP | SVG, PDF, EPS, AI, CDR |

**SVG** to grafika wektorowa zapisana tekstem — tak samo jak strona HTML.
Przeglądarka sama ją rysuje. W okienku poniżej jest prostokąt, koło
i **krzywa Béziera** (`path` z literą `C`): krzywa zaczyna się w punkcie
(10, 100), kończy w (190, 100), a dwa **punkty kontrolne** (60, 30) i (140, 150)
przyciągają ją do siebie — linia nie przechodzi przez nie.

!!! example "Przewiduj"

    Zmień w okienku `width="200" height="150"` na `width="600" height="450"`.
    Czy rysunek będzie rozmazany jak powiększone zdjęcie? Co się stanie
    z krzywą, gdy pierwszy punkt kontrolny `60 30` zmienisz na `60 150`?

    ??? success "Przewiduj, potem sprawdź wynik"

        Rysunek urośnie trzy razy i nadal będzie ostry — przeglądarka
        narysuje kształty od nowa w większej skali. Po zmianie punktu
        kontrolnego pierwsza połowa krzywej wygnie się w dół, a nie w górę:
        punkt kontrolny „ciągnie” linię w swoją stronę.

<div class="html-podglad" markdown="0" data-wysokosc="180">
<textarea hidden data-jezyk="html">
<svg viewBox="0 0 200 150" width="200" height="150">
  <rect x="10" y="10" width="80" height="60" fill="#1565c0"/>
  <circle cx="150" cy="50" r="35" fill="orange" stroke="black" stroke-width="3"/>
  <path d="M 10 100 C 60 30, 140 150, 190 100"
        fill="none" stroke="green" stroke-width="4"/>
</svg>
</textarea>
</div>

---

## 3. Modele barw

### RGB — kolory ze światła

Ekran świeci trzema kolorami: **czerwonym** (R), **zielonym** (G)
i **niebieskim** (B). Mieszając ich światło, uzyskuje się każdy kolor;
im więcej światła, tym jaśniej — wszystkie trzy na maksimum dają **biel**.
To **mieszanie addytywne** (sumujące). Każda składowa ma 8 bitów, czyli
wartość od 0 do 255.

W CSS i w programach graficznych kolor zapisuje się często **szesnastkowo**:
`#RRGGBB`, po dwie cyfry szesnastkowe na składową. `ff` = 255, `80` = 128,
`00` = 0.

| Zapis | RGB | Kolor |
| --- | --- | --- |
| `#ff0000` | 255, 0, 0 | czerwony |
| `#ffffff` | 255, 255, 255 | biały |
| `#000000` | 0, 0, 0 | czarny |
| `#808080` | 128, 128, 128 | szary — równe składowe dają odcień szarości |

!!! example "Przewiduj"

    Jakiego koloru będą próbki `#ffff00` i `#ff8000`? Zastanów się, co
    powstaje ze światła czerwonego i zielonego razem.

    ??? success "Przewiduj, potem sprawdź wynik"

        `#ffff00` — **żółty**: czerwone i zielone światło dają żółte.
        `#ff8000` — **pomarańczowy**: pełna czerwień i połowa zieleni.
        Na kartce farbą by tak nie wyszło — tam mieszanie działa odwrotnie
        (niżej, CMYK).

<div class="html-podglad" markdown="0" data-wysokosc="90">
<textarea hidden data-jezyk="html">
<div class="probka" style="background:#ff0000">#ff0000</div>
<div class="probka" style="background:#00ff00">#00ff00</div>
<div class="probka" style="background:#0000ff">#0000ff</div>
<div class="probka" style="background:#ffff00">#ffff00</div>
<div class="probka" style="background:#ff8000">#ff8000</div>
</textarea>
<textarea hidden data-jezyk="css">
.probka {
  display: inline-block;
  width: 90px;
  padding: 24px 0;
  text-align: center;
  font-family: monospace;
  color: white;
  text-shadow: 0 0 3px black;
}
</textarea>
</div>

### CMYK — kolory z farby

Drukarka nie świeci, tylko nakłada farbę, która **pochłania** część światła.
Farby to **cyjan** (C), **magenta** (M), **żółta** (Y) i **czarna** (K).
Im więcej farby, tym ciemniej — to **mieszanie subtraktywne**
(odejmujące). Czarna farba jest osobno, bo z trzech kolorowych wychodzi
brudny ciemny brąz, a nie głęboka czerń.

| Model | Gdzie | Mieszanie | Wszystkie składowe na maksimum |
| --- | --- | --- | --- |
| **RGB** | ekran, telefon, strona WWW, zdjęcie z aparatu | addytywne (światło) | biel |
| **CMYK** | druk: ulotka, plakat, wizytówka | subtraktywne (farba) | ciemny kolor (prawie czerń) |
| **HSV** | okno wyboru koloru w programach | odcień, nasycenie, jasność — wygodne dla człowieka | — |

:material-plus-circle: Nie każdy kolor z ekranu da się wydrukować:
intensywne zielenie i błękity RGB po przeliczeniu na CMYK bledną.
Dlatego plik do drukarni przygotowuje się w CMYK albo sprawdza
w podglądzie wydruku, zanim zamówi się sto plakatów.

---

## 4. Formaty plików i kompresja

Kompresja zmniejsza plik. **Bezstratna** zapisuje obraz krócej, ale po
otwarciu każdy piksel jest dokładnie taki sam. **Stratna** wyrzuca
szczegóły, których oko prawie nie widzi — plik jest dużo mniejszy, ale
każdy kolejny zapis pogarsza jakość.

| Format | Rodzaj | Kompresja | Przezroczystość | Najlepszy do |
| --- | --- | --- | :---: | --- |
| **JPEG** (`.jpg`) | rastrowy | stratna (wybierasz jakość) | nie | zdjęcia |
| **PNG** | rastrowy | bezstratna | tak | zrzuty ekranu, grafika z tekstem, logo w pikselach |
| **GIF** | rastrowy | bezstratna, najwyżej 256 kolorów | tak (bez półprzezroczystości) | proste animacje |
| **WebP** | rastrowy | stratna albo bezstratna | tak | zdjęcia i grafika na stronę WWW — mniejsze pliki |
| **SVG** | wektorowy | — (to tekst) | tak | logo i ikony na stronę |
| **PDF** | wektorowy, może zawierać zdjęcia | różna | tak | dokumenty i pliki do druku |

Każdy program ma też **własny format roboczy**, który zapamiętuje warstwy,
maski i ustawienia: GIMP — **XCF**, Inkscape — pełny SVG, Blender —
**.blend**. Pracujesz i zapisujesz w formacie roboczym, a do wysłania
**eksportujesz** do JPEG, PNG albo WebP.

!!! example "Przewiduj"

    :material-plus-circle: Dobierz format: a) zdjęcie z wycieczki do galerii
    na stronie szkoły, b) logo klasy na stronę, które ma być ostre na
    każdym ekranie, c) zrzut ekranu z kodem do instrukcji, d) plakat do
    drukarni.

    ??? success "Przewiduj, potem sprawdź wynik"

        a) **JPEG** albo **WebP** — zdjęcie z płynnymi przejściami barw,
        a stratna kompresja daje kilkakrotnie mniejszy plik.
        b) **SVG** — wektor, ostry w każdej skali (jeśli trzeba piksele —
        PNG z przezroczystym tłem).
        c) **PNG** — bezstratnie; JPEG rozmywa ostre krawędzie liter
        i dookoła tekstu pojawiają się „brudne” piksele.
        d) **PDF** w CMYK, z grafiką w rozdzielczości do druku (300 DPI).

---

## 5. Edycja zdjęć: operacje, warstwy i maski

Przykłady są dla **GIMP**. W Photoshopie i w Photopei (darmowej, w przeglądarce)
narzędzia nazywają się podobnie i są w podobnych menu.

| Operacja | Gdzie w GIMP | Po co |
| --- | --- | --- |
| kadrowanie | narzędzie *Kadrowanie* (++shift+c++) | wycięcie fragmentu, poprawa kompozycji |
| skalowanie | *Obraz → Skaluj obraz* | zmiana liczby pikseli, np. do 1200 px szerokości na stronę |
| obrót i prostowanie | *Obraz → Przekształć*, narzędzie *Obrót* | wyprostowanie krzywego horyzontu |
| jasność i kontrast | *Kolory → Poziomy*, *Kolory → Krzywe* | zbyt ciemne albo „płaskie” zdjęcie |
| retusz | narzędzie *Klonowanie*, *Leczenie* | usunięcie kropki, zarysowania, przypadkowego przechodnia |
| zaznaczenie | *Zaznaczanie prostokątne*, *Różdżka*, *Lasso* | ograniczenie zmiany do części obrazu |
| eksport | *Plik → Eksportuj jako* (++shift+ctrl+e++) | zapis do JPEG, PNG, WebP |

### Warstwy i maski

:material-plus-circle: **rozszerzenie**

Obraz w programie graficznym może mieć kilka **warstw** ułożonych jedna na
drugiej, jak folie na rzutniku. Zmiany na jednej warstwie nie ruszają
pozostałych.

**Maska warstwy** decyduje, które części warstwy widać — bez usuwania
pikseli. Malujesz po masce w odcieniach szarości:

| Kolor na masce | Efekt na warstwie |
| --- | --- |
| biały | widać |
| czarny | ukryte (widać warstwę pod spodem) |
| szary | półprzezroczyste — miękkie przejście |

Gumka usuwa piksele na zawsze. Pomyłkę na masce poprawiasz białym pędzlem —
dlatego mówimy o **edycji nieniszczącej**. W GIMP maskę dodajesz przez
*Warstwa → Maska → Dodaj maskę warstwy* (wybierz „Biel — pełne krycie”).

!!! example "Przewiduj"

    Górna warstwa to niebo, dolna — zdjęcie miasta. Na masce górnej warstwy
    malujesz miękkim **czarnym** pędzlem po dolnej części obrazu. Co
    zobaczysz w tym miejscu? A co, jeśli potem przejdziesz tam pędzlem
    w 50% szarości?

    ??? success "Przewiduj, potem sprawdź wynik"

        Czarny ukrywa górną warstwę, więc w dolnej części zobaczysz miasto,
        a dzięki miękkiej krawędzi pędzla przejście między niebem a miastem
        będzie łagodne. Szary pędzel przywróci niebo do połowy — oba
        zdjęcia będą widoczne naraz, jak przez mgłę.

---

## 6. Rysowanie wektorowe

Przykłady są dla **Inkscape**. Każdy element rysunku to **obiekt**, który
możesz przesuwać, skalować i przebarwiać niezależnie od innych. Obiekt ma
**wypełnienie** (kolor środka) i **kontur** (kolor i grubość linii).

| Narzędzie / polecenie | Skrót | Do czego |
| --- | :---: | --- |
| prostokąt, elipsa, gwiazda | ++r++, ++e++, `*` | figury gotowe |
| *Krzywe Béziera* (pióro) | ++b++ | rysowanie własnych kształtów z węzłów |
| *Edycja węzłów* | ++n++ | przesuwanie węzłów i uchwytów krzywej |
| *Ścieżka → Suma / Różnica* | — | łączenie i wycinanie kształtów |
| *Tekst* | ++t++ | napisy (przed wysłaniem do drukarni: *Ścieżka → Obiekt w ścieżkę*) |
| *Plik → Eksportuj* | ++shift+ctrl+e++ | eksport do PNG w wybranej rozdzielczości |

**Krzywa Béziera** składa się z **węzłów**, przez które przechodzi linia,
i **uchwytów** (punktów kontrolnych), które ustalają, jak linia wygina się
między węzłami. Pióro: kliknięcie stawia węzeł z linią prostą,
**kliknięcie z przeciągnięciem** — węzeł z łukiem. Kształt zamykasz,
klikając pierwszy węzeł.

### Wektorowy obrys własnego zdjęcia

:material-plus-circle: **rozszerzenie**

Logo na podstawie prawdziwego przedmiotu (kubka, klucza, liścia) robi się
tak:

1. Zrób zdjęcie przedmiotu na jednolitym tle i zaimportuj je do Inkscape
   (*Plik → Importuj*).
2. Zmniejsz krycie zdjęcia i zablokuj je (panel *Warstwy i obiekty*), żeby
   nie przesuwało się przy rysowaniu.
3. Obrysuj kontur piórem ++b++ — węzły stawiaj w narożnikach i tam, gdzie
   łuk zmienia kierunek. Mniej węzłów to gładsza linia.
4. Popraw kształt narzędziem ++n++, nadaj wypełnienie, usuń zdjęcie.
5. Zapisz jako SVG (*Plik → Zapisz jako → Zwykły SVG*) i wyeksportuj PNG
   z przezroczystym tłem.

Automat *Ścieżka → Wektoryzuj bitmapę* (++shift+alt+b++) zrobi obrys
sam, ale zwykle daje setki węzłów i poszarpane krawędzie — do logo lepszy
jest obrys ręczny.

---

## 7. Grafika 3D

Przykłady są dla **Blendera** (bezpłatny, blender.org). Nazwy w menu
podajemy po angielsku — tak wygląda program po instalacji i tak opisuje
go większość poradników.

### Scena i siatka

Grafika 3D dokłada trzecią oś: **X** (w prawo), **Y** (w głąb), **Z**
(w górę). Obiekt to **siatka** (*mesh*) zbudowana z:

| Element | Po angielsku | Co to jest |
| --- | --- | --- |
| wierzchołek | vertex | punkt w przestrzeni (x, y, z) |
| krawędź | edge | odcinek łączący dwa wierzchołki |
| ściana | face | wielokąt rozpięty na krawędziach — to on jest widoczny na renderze |

!!! example "Przewiduj"

    Ile wierzchołków, krawędzi i ścian ma sześcian — domyślny obiekt
    nowej sceny w Blenderze?

    ??? success "Przewiduj, potem sprawdź wynik"

        **8** wierzchołków, **12** krawędzi, **6** ścian. Sprawdzisz to
        w Blenderze: ++tab++ (tryb edycji) i w menu *Overlays* włącz
        *Statistics* — liczby pojawią się w rogu widoku.

| Czynność | Skrót w Blenderze |
| --- | :---: |
| dodaj obiekt (*Add → Mesh*: Cube, UV Sphere, Cylinder…) | ++shift+a++ |
| przesuń / obróć / skaluj | ++g++ / ++r++ / ++s++ (potem ++x++, ++y++ albo ++z++ — wzdłuż osi) |
| tryb obiektu ↔ tryb edycji siatki | ++tab++ |
| wyciągnij ścianę (ekstruzja) | ++e++ |
| widok z kamery | ++num0++ |
| render | ++f12++, zapis: *Image → Save As* |

Prosta scena to kilka brył ustawionych obok siebie — **kompozycja
obiektów**: stół z prostopadłościanów, na nim kula i walec.

### Bryła obrotowa

:material-plus-circle: **rozszerzenie**

Wazon, kieliszek, kolumna i butelka są **symetryczne obrotowo** — powstają
z obrotu **profilu** (połowy przekroju) wokół osi. Rysujesz w trybie edycji
tylko linię profilu, a potem dodajesz modyfikator **Screw** (*Add Modifier →
Generate → Screw*), który obraca ją o 360° wokół osi Z i tworzy z niej
powierzchnię. Liczba kroków (*Steps*) decyduje, jak gładka będzie bryła.

### Materiał, światło, kamera i render

1. **Materiał** — kolor, chropowatość (*Roughness*: 0 — lustro, 1 — mat),
   metaliczność. Bez materiału obiekt jest szary.
2. **Światło** — scena bez światła jest czarna. Typy: punktowe (*Point*),
   słoneczne (*Sun*), reflektor (*Spot*), powierzchniowe (*Area*).
3. **Kamera** — wyznacza kadr. Render pokazuje tylko to, co widzi kamera.
4. **Render** — program liczy obraz 2D sceny.

| Silnik w Blenderze | Jak liczy | Kiedy |
| --- | --- | --- |
| **EEVEE** | głównie **rasteryzacją**, jak gry komputerowe — trójkąty siatki zamienia na piksele, efekty światła przybliża | szybki podgląd, animacje, gdy liczy się czas |
| **Cycles** | **śledzeniem promieni** (*path tracing*) — śledzi drogę światła odbitego od wielu powierzchni | realistyczne odbicia, cienie i szkło; wolniej, obraz „szumi”, dopóki nie policzy się wielu próbek |

### Model budynku

:material-star: **dopełnienie**

Prosty dom buduje się z kilku brył:

1. **Ściany** — przeskalowany sześcian (++s++ ++x++, ++s++ ++y++, ++s++ ++z++).
2. **Dach** — dołóż drugi prostopadłościan na ściany, w trybie edycji
   zaznacz jego górną ścianę i spłaszcz ją do linii (++s++ ++y++ ++0++) —
   powstanie kalenica i dwie połacie. Inny sposób: graniastosłup
   trójkątny (*Cylinder* z 3 wierzchołkami w podstawie, obrócony o 90°).
3. **Okna i drzwi** — mały prostopadłościan przechodzący przez ścianę
   i modyfikator **Boolean** w trybie *Difference* na ścianie: z bryły
   zostaje wycięty otwór. Prostopadłościan pomocniczy potem ukryj.
4. **Powtórzenia** — rząd jednakowych okien daje modyfikator **Array**
   zamiast kopiowania każdego osobno.

---

!!! warning "Najczęstsze błędy"

    | Objaw | Przyczyna i naprawa |
    | --- | --- |
    | logo na stronie jest rozmazane albo „poszarpane” | powiększona grafika rastrowa — użyj SVG albo eksportuj PNG od razu w docelowym rozmiarze |
    | wokół napisów na obrazku są brudne plamki | tekst zapisany jako JPEG — dla grafiki z tekstem użyj PNG |
    | ulotka z drukarni ma inne, bledsze kolory niż na ekranie | plik przygotowany w RGB — sprawdź kolory w CMYK przed drukiem |
    | zdjęcie na stronie ładuje się bardzo długo | plik prosto z aparatu (kilka tysięcy pikseli, kilka MB) — przeskaluj do ok. 1200–1600 px i zapisz jako JPEG albo WebP |
    | :material-plus-circle: tło, które miało być przezroczyste, jest białe | eksport do JPEG (nie ma przezroczystości) albo brak kanału alfa — eksportuj do PNG, w GIMP *Warstwa → Przezroczystość → Dodaj kanał alfa* |
    | :material-plus-circle: po fotomontażu nie da się poprawić krawędzi | użyta gumka zamiast maski — piksele zniknęły; pracuj na masce i zapisuj XCF |
    | render jest czarny | brak światła w scenie albo kamera skierowana w pustkę — dodaj *Light*, ustaw widok ++num0++ |
    | :material-star: modyfikator Boolean nie wycina otworu | bryła pomocnicza nie przechodzi przez całą ścianę albo wybrano *Union* zamiast *Difference* |

---

## Ćwiczenia

Ćwiczenie 1 robisz na pierwszej lekcji, a ćwiczenia 2, 3 i 4 — na kolejnych.
Punkty bez oznaczenia są dla wszystkich; oznaczone :material-plus-circle:
i :material-star: — na wyższą ocenę. Wyniki wpisujesz do karty pracy.

### :material-image: Ćwiczenie 1 — format a rozmiar pliku

1. Weź jedno zdjęcie z telefonu. Zapisz jego rozdzielczość i rozmiar pliku
   (*Właściwości* pliku albo *Obraz → Właściwości obrazu* w GIMP).
2. Oblicz, ile zajmowałoby bez kompresji (szerokość × wysokość × 3 B).
3. Przeskaluj je do 1200 px szerokości i wyeksportuj trzy razy: JPEG
   z jakością 90, JPEG z jakością 30 i PNG. Porównaj rozmiary plików
   i wygląd w powiększeniu.
4. :material-plus-circle: Napisz, który plik wstawisz na stronę szkoły
   i dlaczego.

### :material-image-edit: Ćwiczenie 2 — poprawa zdjęcia i fotomontaż

1. Wykadruj zdjęcie z ćwiczenia 1 tak, żeby główny obiekt nie stał
   dokładnie na środku, wyprostuj je i popraw jasność *Poziomami* albo
   *Krzywymi*.
2. Usuń *Klonowaniem* jeden drobny element (kropkę, zarysowanie, kabel).
3. :material-plus-circle: Otwórz drugie zdjęcie jako nową warstwę
   (*Plik → Otwórz jako warstwy*). Połącz oba zdjęcia maską warstwy
   i miękkim pędzlem tak, żeby nie było ostrej granicy. Zapisz XCF
   i wyeksportuj PNG. Zrób zrzut z widocznym panelem warstw.

??? tip "Podpowiedź 1"

    Maskę dodajesz do **górnej** warstwy — to ona ma znikać w części
    obrazu. Sprawdź w panelu warstw, czy aktywna (podświetlona) jest
    miniatura maski, a nie zdjęcia.

??? tip "Podpowiedź 2"

    Maluj po masce pędzlem z miękką krawędzią (duży rozmiar, twardość
    nisko). Czarny ukrywa, biały przywraca — klawisz ++x++ zamienia
    kolory pierwszoplanowy i tła.

??? tip "Podpowiedź 3"

    *Warstwa → Maska → Dodaj maskę warstwy → Biel (pełne krycie)*, potem
    narzędzie *Gradient* od czerni do bieli przeciągnięte w poprzek miejsca
    łączenia — daje równe, płynne przejście w jednym ruchu. Resztę popraw
    pędzlem.

### :material-vector-bezier: Ćwiczenie 3 — logo z krzywych Béziera

1. Narysuj w Inkscape proste logo klasy z co najmniej trzech obiektów:
   figura, napis i kształt narysowany piórem ++b++. Użyj najwyżej trzech
   kolorów.
2. :material-plus-circle: Zrób zdjęcie przedmiotu (kubek, klucz, liść)
   i obrysuj go piórem według kroków z sekcji 6 — obrys ma być częścią logo.
3. Zapisz jako *Zwykły SVG* i wyeksportuj PNG 512 × 512 px z przezroczystym
   tłem. Zrób zrzut z zaznaczoną krzywą i widocznymi węzłami.

??? tip "Podpowiedź 1"

    Zacznij od zdjęcia o mocnym kontraście przedmiotu z tłem. Zablokuj je
    i zmniejsz krycie do ok. 50% — wtedy widzisz jednocześnie zdjęcie
    i swoją linię.

??? tip "Podpowiedź 2"

    Węzeł stawiaj tam, gdzie kontur zmienia kierunek. Na łuku kliknij
    i **przeciągnij** — wyciągasz uchwyty. ++enter++ kończy krzywą, a
    kliknięcie w pierwszy węzeł ją zamyka (tylko zamknięty kształt da się
    wypełnić kolorem).

??? tip "Podpowiedź 3"

    Za dużo węzłów? Zaznacz krzywą narzędziem ++n++ i użyj
    *Ścieżka → Uprość* (++ctrl+l++), potem popraw pojedyncze węzły.
    Przezroczyste tło przy eksporcie: w oknie *Eksportuj* sprawdź, czy
    kolor tła ma krycie 0.

### :material-cube-outline: Ćwiczenie 4 — scena 3D i render

1. W Blenderze zbuduj scenę z co najmniej trzech brył (np. stół
   z prostopadłościanów i kula na blacie). Nadaj każdej materiał w innym
   kolorze.
2. Ustaw światło i kamerę, wyrenderuj (++f12++) i zapisz obraz PNG.
3. :material-plus-circle: Dodaj do sceny bryłę obrotową (wazon albo
   kieliszek) z profilu i modyfikatora *Screw*.
4. :material-star: Zamiast stołu zbuduj prosty budynek: ściany, dach,
   co najmniej dwa okna i drzwi wycięte modyfikatorem *Boolean*.
   Wyrenderuj scenę w EEVEE i w Cycles i porównaj obrazy.

??? tip "Podpowiedź 1"

    Render czarny albo pusty? Naciśnij ++num0++ — widzisz to samo co
    kamera. Jeśli bryły są poza kadrem, zaznacz kamerę i ustaw ją ++g++
    i ++r++, albo użyj *View → Align View → Align Active Camera to View*.

??? tip "Podpowiedź 2"

    Bryła obrotowa: dodaj *Mesh → Plane*, w trybie edycji usuń wszystko
    poza jednym wierzchołkiem i wyciągaj kolejne punkty profilu ++e++
    po boku osi Z. Potem modyfikator *Screw*: oś Z, *Steps* ok. 32.

??? tip "Podpowiedź 3"

    Okno: dodaj mały prostopadłościan, ustaw go tak, żeby przebijał ścianę
    na wylot. Zaznacz ścianę → *Add Modifier → Generate → Boolean*,
    *Difference*, w polu *Object* wskaż prostopadłościan. Potem ukryj
    prostopadłościan (ikona oka) — otwór zostaje.

---

## Sprawdź się

Test z natychmiastową odpowiedzią. **Nie jest oceniany i nic nie wysyła.**

<div class="quiz" markdown="0">
<script type="application/json">
[
 {
  "pytanie": "Ile zajmuje nieskompresowany obraz 1920 × 1080 pikseli zapisany w 24 bitach na piksel?",
  "opcje": ["około 2 MB", "około 6 MB", "około 50 MB", "24 KB"],
  "poprawna": 1,
  "wyjasnienie": "24 bity to 3 bajty na piksel: 1920 · 1080 · 3 = 6 220 800 B, czyli około 6 MB. Około 50 MB wyjdzie, jeśli policzysz bity zamiast bajtów (1920 · 1080 · 24)."
 },
 {
  "pytanie": "Logo powiększone dziesięciokrotnie jest ostre. W jakiej postaci zapisano je najpewniej?",
  "opcje": ["JPEG", "PNG", "SVG", "GIF"],
  "poprawna": 2,
  "wyjasnienie": "SVG jest wektorowy — kształty rysuje się od nowa w każdej skali. JPEG, PNG i GIF to piksele, które przy powiększeniu się rozmazują albo tworzą schodki."
 },
 {
  "pytanie": "Jaki kolor zapisuje #00ff00?",
  "opcje": ["czerwony", "zielony", "niebieski", "żółty"],
  "poprawna": 1,
  "wyjasnienie": "Zapis #RRGGBB: czerwona składowa 00, zielona ff (255), niebieska 00 — czysta zieleń. Żółty to #ffff00, bo powstaje z czerwonego i zielonego światła."
 },
 {
  "pytanie": "Przygotowujesz ulotkę do drukarni. W jakim modelu barw powinien być plik?",
  "opcje": ["RGB, bo tak wygląda na ekranie", "CMYK", "HSV", "w skali szarości"],
  "poprawna": 1,
  "wyjasnienie": "Drukarnia nakłada cztery farby: cyjan, magentę, żółtą i czarną. Kolory z RGB po przeliczeniu mogą wyjść bledsze — lepiej sprawdzić je przed drukiem."
 },
 {
  "pytanie": "Zrzut ekranu z fragmentem kodu do instrukcji. Który format wybrać?",
  "opcje": ["JPEG z jakością 30", "PNG", "SVG", "GIF z 16 kolorami"],
  "poprawna": 1,
  "wyjasnienie": "PNG zapisuje bezstratnie, więc litery zostają ostre. JPEG przy ostrych krawędziach tekstu tworzy brudne plamki, a zrzut ekranu to piksele, nie wektor."
 },
 {
  "pytanie": "Na masce górnej warstwy malujesz czarnym pędzlem. Co się dzieje?",
  "opcje": ["piksele górnej warstwy są usuwane na zawsze", "górna warstwa w tym miejscu znika z widoku, a piksele zostają", "górna warstwa robi się czarna", "dolna warstwa zostaje zamalowana"],
  "poprawna": 1,
  "wyjasnienie": "Czarny na masce ukrywa, biały odsłania. Pikseli nic nie usuwa — dlatego pomyłkę poprawisz białym pędzlem. Tak działa edycja nieniszcząca."
 },
 {
  "pytanie": "Ile wierzchołków ma sześcian w programie 3D?",
  "opcje": ["6", "8", "12", "24"],
  "poprawna": 1,
  "wyjasnienie": "Sześcian ma 8 wierzchołków, 12 krawędzi i 6 ścian. 6 to liczba ścian, a 12 — krawędzi."
 },
 {
  "pytanie": "Który silnik Blendera liczy obraz, śledząc drogę promieni światła, i daje najbardziej realistyczne odbicia?",
  "opcje": ["EEVEE", "Cycles", "Workbench", "żaden — Blender nie śledzi promieni"],
  "poprawna": 1,
  "wyjasnienie": "Cycles śledzi promienie (path tracing): realistyczne szkło, cienie i odbicia, ale wolniej. EEVEE liczy głównie rasteryzacją, jak gry — szybko, z przybliżonym światłem."
 }
]
</script>
</div>

---

## Karta pracy

Z tego tematu oddajesz **kartę pracy**. Wypełniasz ją przez wszystkie cztery
lekcje: zadanie 1 na pierwszej i drugiej, zadanie 2 na trzeciej, zadanie 3
na czwartej. Do zrzutów ekranu wystarczy ++win+shift+s++.

<div class="kp-podsumowanie" data-karta="grafika-2d-i-3d"></div>

<span id="karta" class="kp-kotwica"></span>

???+ karta "Rozwiń kartę pracy"

    <div class="karta-pracy" data-karta="grafika-2d-i-3d"></div>

### Jak ją oddać

Kliknij **Wyślij do nauczyciela** pod kartą albo pobierz kartę w Wordzie
i dołącz ją w **Dzienniku VULCAN → Zadania domowe**, w zadaniu
*Grafika 2D i 3D — karta pracy*. Termin: najbliższa lekcja po czwartej
lekcji tematu.

---

## Sprawdź, czy rozumiesz

??? question "Grafik dostał od klienta logo w JPEG 200 × 200 px i ma z niego zrobić baner 3 m szerokości. Co mu poradzisz?"

    Z 200 pikseli nie da się zrobić ostrego wydruku na 3 m — każdy piksel
    miałby półtora centymetra. Trzeba poprosić klienta o logo wektorowe
    (SVG, PDF, AI) albo przerysować je jako wektor, krzywymi Béziera.
    Wektor wydrukuje się ostro w każdej wielkości.

??? question ":material-plus-circle: Dlaczego zdjęcie zapisane dziesięć razy w JPEG wygląda coraz gorzej, a w PNG — nie?"

    JPEG przy każdym zapisie od nowa kompresuje obraz stratnie i wyrzuca
    kolejne szczegóły, więc błędy się kumulują. PNG jest bezstratny: po
    każdym zapisie piksele są takie same. Dlatego pracujesz w formacie
    roboczym (XCF) albo PNG, a do JPEG eksportujesz raz, na końcu.

---

!!! info "Materiały uzupełniające"

    - Programy: [GIMP](https://www.gimp.org), [Inkscape](https://inkscape.org), [Blender](https://www.blender.org) — bezpłatne; [Photopea](https://www.photopea.com) działa w przeglądarce
    - Poprzedni temat — kolory w CSS i obrazy na stronie: [Tworzenie stron internetowych](tworzenie-stron-internetowych.md)
    - Następny temat: [Animacja komputerowa](animacja-komputerowa.md)

*Rozmiary plików, wymiary wydruku i liczby kolorów przeliczono. Wygląd
przykładów SVG i próbek kolorów sprawdzono w podglądzie na tej stronie.
Stan sprawdzony 23 listopada 2026 r.*
