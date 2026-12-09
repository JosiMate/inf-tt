/* Wątek roboczy konsoli Pythona.
 *
 * Interpreter (Pyodide — prawdziwy CPython skompilowany do WebAssembly) działa
 * tutaj, a nie na stronie. Dzięki temu nieskończona pętla ucznia nie zawiesza
 * karty: strona w każdej chwili może ten wątek zabić przyciskiem „Zatrzymaj”
 * i uruchomić nowy.
 *
 * Pliki interpretera leżą w repozytorium (assets/pyodide/), a nie na CDN —
 * szkolna sieć potrafi blokować zewnętrzne serwery.
 */
import { loadPyodide } from "../pyodide/pyodide.mjs";

const PLIK = "<twój program>";

/* input() w przeglądarce nie może czekać na klawiaturę tak jak w terminalu,
   więc dane przychodzą z pola „Dane wejściowe”, wiersz po wierszu. Żeby wynik
   wyglądał jak prawdziwa konsola, wpisaną wartość wypisujemy za pytaniem.
   Przy sprawdzaniu zadań pytań i danych nie wypisujemy — porównuje się
   wyłącznie to, co program wypisał sam. */
const PRELUDIUM = `
import builtins, sys

def _konsola_input(prompt=""):
    if _TRYB_ECHO:
        sys.stdout.write(str(prompt))
    linia = sys.stdin.readline()
    if not linia:
        raise EOFError("program czeka na kolejne dane, a pole „Dane wejściowe” się skończyło")
    linia = linia.rstrip("\\n")
    if _TRYB_ECHO:
        sys.stdout.write(linia + "\\n")
    return linia

builtins.input = _konsola_input
_TRYB_ECHO = True

import types as _types
_turtle = _types.ModuleType("turtle")
_turtle.__file__ = "turtle.py"
exec(compile(_TURTLE_ZRODLO, "turtle.py", "exec"), _turtle.__dict__)
sys.modules["turtle"] = _turtle
del _TURTLE_ZRODLO
`;

/* Własny moduł turtle. Prawdziwy (ze stdlib) potrzebuje okna tkinter, którego
   w przeglądarce nie ma, a wątek roboczy nie widzi strony. Ten żółw niczego
   nie rysuje — zapisuje odcinki, kropki i wypełnienia, a po zakończeniu
   programu wątek odsyła je stronie, która rysuje je na <canvas>.
   Nazwy i zachowanie jak w stdlib, więc ten sam program ucznia działa też
   w Thonnym i IDLE. Nie ma w nim ukośników odwrotnych — to szablon JS. */
const TURTLE = `
import math as _math
import json as _json

_LIMIT = 50000

class TurtleGraphicsError(Exception):
    pass

class Vec2D(tuple):
    def __new__(cls, x, y):
        return tuple.__new__(cls, (x, y))
    def __repr__(self):
        return "(%.2f,%.2f)" % (round(self[0], 2) + 0.0, round(self[1], 2) + 0.0)

def _reset():
    global _odcinki, _punkty, _wielokaty, _kolory, _tlo, _tryb_koloru, _domyslny, _ekran
    _odcinki, _punkty, _wielokaty, _kolory = [], [], [], []
    _tlo, _tryb_koloru, _domyslny, _ekran = None, 1.0, None, None

_reset()

def _kolor(args):
    if len(args) == 1:
        args = args[0]
    if isinstance(args, str):
        return args
    try:
        r, g, b = args
    except (TypeError, ValueError):
        raise TurtleGraphicsError("zły kolor: %r — podaj nazwę, np. 'red', albo trzy liczby" % (args,))
    if not all(0 <= v <= _tryb_koloru for v in (r, g, b)):
        raise TurtleGraphicsError("zły kolor: %r — przy colormode(%s) składowe są od 0 do %s"
                                  % ((r, g, b), _tryb_koloru, _tryb_koloru))
    k = 255 / _tryb_koloru
    return "rgb(%d,%d,%d)" % (round(r * k), round(g * k), round(b * k))

def _indeks(nazwa):
    if nazwa not in _kolory:
        _kolory.append(nazwa)
    return _kolory.index(nazwa)

def _nazwa(indeks):
    return "black" if indeks < 0 else _kolory[indeks]

_NIEOBSLUGIWANE = ("Konsola na stronie zna tylko część modułu turtle (ruch, pióro, kolory, "
                   "wypełnianie, circle, dot) — %r nie ma. Uruchom ten program w Thonnym.")

class Turtle:
    def __init__(self, shape=None, undobuffersize=None, visible=None):
        self._x = self._y = self._kat = 0.0
        self._pisze, self._widoczny = True, True
        self._pioro = self._pedzel = -1      # -1 = kolor tekstu strony
        self._grubosc = 1
        self._obrys = None                   # punkty wypełnianej figury

    def __getattr__(self, nazwa):
        raise AttributeError(_NIEOBSLUGIWANE % nazwa)

    def _idz(self, x, y):
        x, y = float(x), float(y)
        if self._pisze:
            _odcinki.append((self._x, self._y, x, y, self._pioro, self._grubosc))
        self._x, self._y = x, y
        if self._obrys is not None:
            self._obrys.append((x, y))

    def forward(self, distance):
        r = _math.radians(self._kat)
        self._idz(self._x + distance * _math.cos(r), self._y + distance * _math.sin(r))
    fd = forward

    def back(self, distance):
        self.forward(-distance)
    bk = backward = back

    def left(self, angle):
        self._kat = (self._kat + angle) % 360
    lt = left

    def right(self, angle):
        self.left(-angle)
    rt = right

    def goto(self, x, y=None):
        if y is None:
            x, y = x
        self._idz(x, y)
    setpos = setposition = goto

    def setx(self, x):
        self._idz(x, self._y)

    def sety(self, y):
        self._idz(self._x, y)

    def setheading(self, to_angle):
        self._kat = to_angle % 360
    seth = setheading

    def home(self):
        self._idz(0, 0)
        self._kat = 0.0

    def circle(self, radius, extent=None, steps=None):
        if extent is None:
            extent = 360
        if steps is None:
            steps = 1 + int(min(11 + abs(radius) / 6.0, 59.0) * abs(extent) / 360)
        w = extent / steps
        l = 2.0 * radius * _math.sin(_math.radians(w / 2))
        if radius < 0:
            l, w = -l, -w
        self.left(w / 2)
        for _ in range(steps):
            self.forward(l)
            self.left(w)
        self.left(-w / 2)

    def position(self):
        return Vec2D(self._x, self._y)
    pos = position

    def xcor(self):
        return self._x

    def ycor(self):
        return self._y

    def heading(self):
        return self._kat

    def distance(self, x, y=None):
        if y is None:
            x, y = x
        return _math.hypot(x - self._x, y - self._y)

    def towards(self, x, y=None):
        if y is None:
            x, y = x
        return _math.degrees(_math.atan2(y - self._y, x - self._x)) % 360

    def penup(self):
        self._pisze = False
    pu = up = penup

    def pendown(self):
        self._pisze = True
    pd = down = pendown

    def isdown(self):
        return self._pisze

    def pensize(self, width=None):
        if width is None:
            return self._grubosc
        self._grubosc = width
    width = pensize

    def pencolor(self, *args):
        if not args:
            return _nazwa(self._pioro)
        self._pioro = _indeks(_kolor(args))

    def fillcolor(self, *args):
        if not args:
            return _nazwa(self._pedzel)
        self._pedzel = _indeks(_kolor(args))

    def color(self, *args):
        if not args:
            return _nazwa(self._pioro), _nazwa(self._pedzel)
        if len(args) == 2:
            self.pencolor(args[0])
            self.fillcolor(args[1])
        else:
            self.pencolor(*args)
            self._pedzel = self._pioro

    def begin_fill(self):
        self._obrys = [(self._x, self._y)]

    def end_fill(self):
        if self._obrys and len(self._obrys) > 2:
            _wielokaty.append((self._obrys, self._pedzel))
        self._obrys = None

    def filling(self):
        return self._obrys is not None

    def dot(self, size=None, *color):
        if size is None:
            size = max(self._grubosc + 4, 2 * self._grubosc)
        k = _indeks(_kolor(color)) if color else self._pioro
        _punkty.append((self._x, self._y, size, k))

    def hideturtle(self):
        self._widoczny = False
    ht = hideturtle

    def showturtle(self):
        self._widoczny = True
    st = showturtle

    def isvisible(self):
        return self._widoczny

    def speed(self, speed=None):
        return 0

    def shape(self, name=None):
        return "classic"

    def getscreen(self):
        return Screen()

RawTurtle = Pen = Turtle

def _brak(*args, **kwargs):
    return None

class _Ekran:
    """Ekran żółwia: tło i tryb kolorów działają, reszta nic nie robi."""
    def __getattr__(self, nazwa):
        if nazwa in _CICHE:
            return _brak
        raise AttributeError(_NIEOBSLUGIWANE % nazwa)
    def bgcolor(self, *args):
        global _tlo
        if not args:
            return _tlo or "white"
        _tlo = _kolor(args)
    def colormode(self, cmode=None):
        global _tryb_koloru
        if cmode is None:
            return _tryb_koloru
        if cmode not in (1, 1.0, 255):
            raise TurtleGraphicsError("colormode przyjmuje 1.0 albo 255")
        _tryb_koloru = cmode
    def turtles(self):
        return [_domyslny] if _domyslny else []

_CICHE = ("setup", "title", "tracer", "update", "delay", "mainloop", "done", "exitonclick",
          "bye", "listen", "screensize", "setworldcoordinates", "clearscreen", "resetscreen")

def Screen():
    global _ekran
    if _ekran is None:
        _ekran = _Ekran()
    return _ekran

def _zolw():
    global _domyslny
    if _domyslny is None:
        _domyslny = Turtle()
    return _domyslny

def _funkcja(nazwa, cel):
    def f(*args, **kwargs):
        return getattr(cel(), nazwa)(*args, **kwargs)
    f.__name__ = nazwa
    return f

_METODY = [n for n in vars(Turtle) if not n.startswith("_")]
_EKRANU = ["bgcolor", "colormode", "turtles"] + list(_CICHE)
for _n in _METODY:
    globals()[_n] = _funkcja(_n, _zolw)
for _n in _EKRANU:
    globals()[_n] = _funkcja(_n, Screen)
del _n

def liczba_odcinkow():
    """Ile różnych odcinków narysowano (cofnięcie po tej samej linii się nie liczy)."""
    rozne = set()
    for x1, y1, x2, y2, _k, _g in _odcinki:
        a, b = (round(x1, 6) + 0.0, round(y1, 6) + 0.0), (round(x2, 6) + 0.0, round(y2, 6) + 0.0)
        if a != b:
            rozne.add((a, b) if a < b else (b, a))
    return len(rozne)

def __getattr__(nazwa):
    raise AttributeError(_NIEOBSLUGIWANE % nazwa)

__all__ = (["Turtle", "RawTurtle", "Pen", "Screen", "Vec2D", "TurtleGraphicsError", "liczba_odcinkow"]
           + _METODY + _EKRANU)

def _eksport():
    if not (_odcinki or _punkty or _wielokaty):
        return ""
    r = lambda v: round(v, 2)
    zostalo = _LIMIT
    odc = [[r(a), r(b), r(c), r(d), k, g] for a, b, c, d, k, g in _odcinki[:zostalo]]
    zostalo -= len(odc)
    wiel = [[[r(v) for p in obrys for v in p], k] for obrys, k in _wielokaty[:zostalo]]
    zostalo -= len(wiel)
    pkt = [[r(x), r(y), s, k] for x, y, s, k in _punkty[:zostalo]]
    return _json.dumps({"odcinki": odc, "wielokaty": wiel, "punkty": pkt, "kolory": _kolory,
                        "tlo": _tlo, "wszystkich": len(_odcinki) + len(_wielokaty) + len(_punkty),
                        "limit": _LIMIT})
`;

let py = null;

const start = (async () => {
  py = await loadPyodide({ indexURL: new URL("../pyodide/", import.meta.url).href });
  py.globals.set("_TURTLE_ZRODLO", TURTLE);
  py.runPython(PRELUDIUM);
  postMessage({ typ: "gotowy", wersja: py.runPython("import sys; sys.version.split()[0]") });
})().catch((e) => {
  postMessage({ typ: "blad-startu", tekst: String(e && e.message || e) });
});

/* Z pełnego śladu wywołań zostawiamy to, co dotyczy programu ucznia —
   wiersze z wnętrza interpretera nic mu nie powiedzą. */
function skrocSlad(tekst) {
  const linie = String(tekst).split("\n");
  const pierwsza = linie.findIndex((l) => l.includes(`File "${PLIK}"`));
  if (pierwsza < 0) return linie.filter((l) => l.trim()).slice(-3).join("\n");
  return ["Traceback (most recent call last):", ...linie.slice(pierwsza)]
    .join("\n").trim().replaceAll(`"${PLIK}"`, "twój program");
}

function strumien(id, typ) {
  const dekoder = new TextDecoder();
  return {
    write: (bufor) => {
      postMessage({ id, typ, tekst: dekoder.decode(bufor, { stream: true }) });
      return bufor.length;
    },
  };
}

onmessage = async ({ data }) => {
  await start;
  if (!py) return;
  const { id, kod, wejscie, echo, dopisek, rysunek } = data;
  py.runPython("_turtle._reset()");

  /* Rysunek żółwia odsyłamy także po błędzie — widać, dokąd program doszedł. */
  const wyslijRysunek = () => {
    if (!rysunek) return;
    try {
      const json = py.runPython("_turtle._eksport()");
      if (json) postMessage({ id, typ: "rysunek", dane: JSON.parse(json) });
    } catch { /* bez rysunku */ }
  };

  const tekst = String(wejscie ?? "").replace(/\r\n/g, "\n");
  const linie = tekst.trim() === "" ? [] : tekst.replace(/\n$/, "").split("\n");
  let i = 0;
  py.setStdin({ stdin: () => (i < linie.length ? linie[i++] : null) });
  py.globals.set("_TRYB_ECHO", echo !== false);

  /* Test „dopisek” sprawdza funkcję ucznia: najpierw wykonujemy jego program,
     wyciszając to, co sam wypisuje, a potem w tej samej przestrzeni nazw
     krótki kod testu — i dopiero jego wynik trafia na stronę. */
  const cisza = { write: (bufor) => bufor.length };
  py.setStdout(dopisek ? cisza : strumien(id, "out"));
  py.setStderr(dopisek ? cisza : strumien(id, "err"));

  // Każde uruchomienie dostaje czystą przestrzeń nazw — jak nowy plik
  // uruchomiony wprost, więc działa też `if __name__ == "__main__":`.
  const przestrzen = py.runPython("dict(__name__='__main__')");
  try {
    await py.runPythonAsync(kod, { globals: przestrzen, filename: PLIK });
    py.runPython("import sys; sys.stdout.flush(); sys.stderr.flush()");
    if (dopisek) {
      py.setStdout(strumien(id, "out"));
      py.setStderr(strumien(id, "err"));
      await py.runPythonAsync(dopisek, { globals: przestrzen, filename: "<test>" });
      py.runPython("import sys; sys.stdout.flush(); sys.stderr.flush()");
    }
    wyslijRysunek();
    postMessage({ id, typ: "koniec", ok: true });
  } catch (e) {
    try { py.runPython("import sys; sys.stdout.flush()"); } catch { /* nic */ }
    wyslijRysunek();
    const pelny = String(e && e.message || e);
    const ostatni = pelny.trim().split("\n").pop();
    postMessage({ id, typ: "koniec", ok: false, blad: skrocSlad(pelny), rodzaj: ostatni.split(":")[0] });
  } finally {
    przestrzen.destroy();
  }
};
