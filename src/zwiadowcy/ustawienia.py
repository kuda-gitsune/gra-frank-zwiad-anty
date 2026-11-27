"""Stałe konfiguracyjne gry dla Etapu 1."""

TYTUL_OKNA: str = "Zwiadowcy: Zasadzka na Trakcie — Etap 1 (Demo)"
SZEROKOSC_OKNA: int = 1200
WYSOKOSC_OKNA: int = 720
DOCELOWE_FPS: int = 60

# Ograniczenie maksymalnego czasu klatki chroni przed skokiem postaci np. przy przeciąganiu okna.
MAKS_CZAS_KLATKI: float = 0.05

# Poziomy pas traktu przez środek ekranu.
DROGA_Y: int = 285
DROGA_WYSOKOSC: int = 150

# Przelicznik statystyki szybkości (1-10) na piksele na sekundę.
MNOZNIK_SZYBKOSCI: float = 30.0
PROMIEN_BOHATERA: float = 18.0

# Kolory RGB dla prostych figur geometrycznych zastępujących grafiki.
KOLOR_LASU: tuple[int, int, int] = (46, 86, 52)
KOLOR_DROGI: tuple[int, int, int] = (168, 142, 104)
KOLOR_KRAWEDZI_DROGI: tuple[int, int, int] = (118, 96, 68)
KOLOR_LINII_DROGI: tuple[int, int, int] = (148, 124, 90)

KOLOR_WILLA: tuple[int, int, int] = (40, 125, 72)
KOLOR_HALTA: tuple[int, int, int] = (58, 92, 74)
KOLOR_HORACEGO: tuple[int, int, int] = (130, 146, 168)

KOLOR_OBWODKI_BOHATERA: tuple[int, int, int] = (230, 235, 225)
KOLOR_AKTYWNEGO: tuple[int, int, int] = (245, 214, 92)
KOLOR_CELOWNIKA: tuple[int, int, int] = (245, 240, 220)
KOLOR_TLA_PASKA: tuple[int, int, int] = (24, 34, 28)
KOLOR_TEKSTU: tuple[int, int, int] = (240, 244, 238)
