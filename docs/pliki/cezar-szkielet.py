# -*- coding: utf-8 -*-
"""
Szyfr Cezara i inne szyfry podstawieniowe — szkielet do ćwiczeń.
Klasa 1, informatyka w zakresie rozszerzonym, PCEiKZ Szczucin.

Uzupełnij funkcje oznaczone słowem TODO, a potem uruchom ten plik.
Testy na dole sprawdzą twoje rozwiązanie i wypiszą, co przechodzi,
a co nie. Nie zmieniaj treści testów — zmieniaj funkcje.

Umowa dla wszystkich szyfrów: tekst najpierw zamieniamy na WIELKIE
litery (tekst.upper()). Litery A–Z szyfrujemy, każdy inny znak
(spacja, cyfra, przecinek, polska litera) przepisujemy bez zmian.
"""

ALFABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


# ─────────────────────────────────────────────────────── ZADANIE 1
def cezar(tekst, k):
    """Szyfr Cezara z kluczem k (k może być dowolną liczbą całkowitą,
    także ujemną albo większą niż 25).
    Numer litery: ALFABET.index(znak); nowa litera: ALFABET[(numer + k) % 26].
    cezar("Kot", 3) → "NRW".
    """
    wynik = ""
    # TODO
    return wynik


# ─────────────────────────────────────────────────────── ZADANIE 2
def odszyfruj_cezar(szyfrogram, k):
    """Odwrotność funkcji cezar — jednym wierszem."""
    return ""  # TODO


def zlam_cezar(szyfrogram, slowo):
    """Atak siłowy ze wskazówką: wiadomo, że w tekście jawnym jest
    słowo `slowo`. Sprawdź klucze 0, 1, …, 25 i zwróć PIERWSZY, dla
    którego odszyfrowany tekst zawiera to słowo. Gdy żaden — None.
    """
    return None  # TODO


# ─────────────────────────────────────────────────────── ZADANIE 3
def atbash(tekst):
    """Szyfr Atbasz: A↔Z, B↔Y, C↔X, … — litera o numerze i zamienia
    się w literę o numerze 25 − i. atbash("ABC") → "ZYX".
    """
    wynik = ""
    # TODO
    return wynik


# ─────────────────────────────────── ZADANIE 4 (na ocenę wyższą)
def alfabet_z_hasla(haslo):
    """Alfabet szyfru z hasłem: najpierw litery hasła (wielkie, każda
    tylko raz, w kolejności pierwszego wystąpienia, bez znaków spoza
    A–Z), potem pozostałe litery alfabetu w zwykłej kolejności.
    alfabet_z_hasla("szczucin") → "SZCUINABDEFGHJKLMOPQRTVWXY".
    """
    return ""  # TODO


def podstaw(tekst, alfabet_szyfru):
    """Ogólny szyfr podstawieniowy: litera ALFABET[i] zamienia się
    w alfabet_szyfru[i]."""
    wynik = ""
    # TODO
    return wynik


# ─────────────────────────────────── ZADANIE 5 (na ocenę wyższą)
def vigenere(tekst, haslo):
    """Szyfr Vigenère'a: każda kolejna LITERA tekstu jest przesuwana
    Cezarem o numer kolejnej litery hasła (A = 0, B = 1, …); hasło
    powtarza się w kółko. Znaki spoza A–Z przepisujemy i NIE zużywają
    one litery hasła.
    vigenere("ATAK O SWICIE", "LEW") → "LXWV S OHMYTI".
    """
    wynik = ""
    # TODO
    return wynik


# ═══════════════════════════════════════════════════════ TESTY
def _sprawdz(opis, otrzymane, oczekiwane):
    ok = otrzymane == oczekiwane
    print(f"  {'OK  ' if ok else 'ŹLE '} {opis} → {otrzymane!r}   (oczekiwane {oczekiwane!r})")
    return ok


def _bezpiecznie(funkcja, *argumenty):
    try:
        return funkcja(*argumenty)
    except Exception as blad:
        return f"błąd: {blad}"


def sprawdz():
    testy = [
        ("Zadanie 1 — szyfr Cezara", cezar, [
            (("Kot", 3), "NRW"), (("ZYSK", 3), "CBVN"), (("Ala ma kota!", 1), "BMB NB LPUB!"),
            (("XYZ", 29), "ABC"), (("ABC", -1), "ZAB"), (("Żółw 2027", 5), "ŻÓŁB 2027"),
        ]),
        ("Zadanie 2 — odszyfrowanie", odszyfruj_cezar, [
            (("NRW", 3), "KOT"), (("CBVN", 3), "ZYSK"), (("BMB NB LPUB!", 27), "ALA MA KOTA!"),
        ]),
        ("Zadanie 2 — łamanie ze wskazówką", zlam_cezar, [
            (("WTSOS AMIGDSVIQ", "SPOKO"), 4), (("ESPA TOLE", "TOLE"), 0),
            (("VCLPG UBMQNC", "SZKOLA"), 2), (("ZNETUREVGN TBGBJR", "GOTOWE"), 13),
            (("ABC", "XYZW"), None),
        ]),
        ("Zadanie 3 — Atbasz", atbash, [
            (("ABC",), "ZYX"), (("Hello, World",), "SVOOL, DLIOW"), (("SVOOL",), "HELLO"),
        ]),
        ("Zadanie 4 — alfabet z hasłem", alfabet_z_hasla, [
            (("szczucin",), "SZCUINABDEFGHJKLMOPQRTVWXY"), (("KLUCZ",), "KLUCZABDEFGHIJMNOPQRSTVWXY"),
            (("A-Z!",), "AZBCDEFGHIJKLMNOPQRSTUVWXY"),
        ]),
        ("Zadanie 4 — podstawienie", podstaw, [
            (("Kot", "SZCUINABDEFGHJKLMOPQRTVWXY"), "FKQ"),
            (("abc xyz", "ZYXWVUTSRQPONMLKJIHGFEDCBA"), "ZYX CBA"),
            (("Szyfr", "DEFGHIJKLMNOPQRSTUVWXYZABC"), "VCBIU"),
        ]),
        ("Zadanie 5 — Vigenère", vigenere, [
            (("ATAK O SWICIE", "LEW"), "LXWV S OHMYTI"), (("abc", "B"), "BCD"),
            (("TAJNE", "A"), "TAJNE"), (("KOT, PIES", "AB"), "KPT, QIFS"),
        ]),
    ]
    zaliczone = wszystkie = 0
    for naglowek, funkcja, przypadki in testy:
        print(naglowek)
        for argumenty, oczekiwane in przypadki:
            opis = f"{funkcja.__name__}{argumenty}".replace(",)", ")")
            zaliczone += _sprawdz(opis, _bezpiecznie(funkcja, *argumenty), oczekiwane)
            wszystkie += 1
        print()
    print(f"Zaliczone: {zaliczone} z {wszystkie}")
    if zaliczone == wszystkie:
        print("Wszystko działa.")


if __name__ == "__main__":
    sprawdz()
