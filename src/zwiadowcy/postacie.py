"""Modele bohaterów drużyny oraz ich ruch i celowanie."""

import math
from dataclasses import dataclass

from zwiadowcy.ustawienia import (
    KOLOR_HALTA,
    KOLOR_HORACEGO,
    KOLOR_WILLA,
    MNOZNIK_SZYBKOSCI,
    PROMIEN_BOHATERA,
)


@dataclass
class Bohater:
    """Reprezentuje pojedynczego bohatera drużyny na mapie 2D z góry."""

    imie: str
    rola: str
    x: float
    y: float
    szybkosc_statystyka: int
    promien: float
    kolor: tuple[int, int, int]
    ksztalt: str
    kat_patrzenia: float = 0.0

    def predkosc_px(self) -> float:
        """Przelicza statystykę szybkości (1-10) na prędkość w pikselach na sekundę."""
        return self.szybkosc_statystyka * MNOZNIK_SZYBKOSCI

    def porusz(
        self,
        kierunek_x: float,
        kierunek_y: float,
        czas_klatki: float,
        szerokosc_mapy: float,
        wysokosc_mapy: float,
    ) -> None:
        """Przesuwa bohatera zgodnie z kierunkiem WSAD i czasem klatki (dt)."""
        if kierunek_x == 0.0 and kierunek_y == 0.0:
            return

        # Dzielimy przez math.hypot, żeby przy trzymaniu np. W + D postać nie biegła szybciej po skosie.
        dlugosc = math.hypot(kierunek_x, kierunek_y)
        kierunek_x = kierunek_x / dlugosc
        kierunek_y = kierunek_y / dlugosc

        # Mnożenie przez czas_klatki (dt) daje stałą prędkość niezależnie od liczby klatek na sekundę.
        dystans = self.predkosc_px() * czas_klatki
        nowe_x = self.x + kierunek_x * dystans
        nowe_y = self.y + kierunek_y * dystans

        # Zatrzymujemy środek postaci tak, aby jej obrys nie wyszedł poza granice ekranu.
        nowe_x = max(self.promien, min(szerokosc_mapy - self.promien, nowe_x))
        nowe_y = max(self.promien, min(wysokosc_mapy - self.promien, nowe_y))

        self.x = nowe_x
        self.y = nowe_y

    def ustaw_kierunek_patrzenia(self, cel_x: float, cel_y: float) -> None:
        """Ustawia kąt patrzenia bohatera w stronę wskazanego punktu (np. kursora myszy)."""
        roznica_x = cel_x - self.x
        roznica_y = cel_y - self.y

        if roznica_x == 0.0 and roznica_y == 0.0:
            return

        # math.atan2 wyznacza pełny kąt 360 stopni od bohatera do kursora bez dzielenia przez zero.
        self.kat_patrzenia = math.atan2(roznica_y, roznica_x)


def utworz_druzyne() -> list[Bohater]:
    """Tworzy startową drużynę ustawioną po północnej stronie drogi."""
    will = Bohater(
        imie="Will",
        rola="Zwiadowca",
        x=260.0,
        y=210.0,
        szybkosc_statystyka=9,
        promien=PROMIEN_BOHATERA,
        kolor=KOLOR_WILLA,
        ksztalt="kolo",
    )
    halt = Bohater(
        imie="Halt",
        rola="Mistrz Zwiadowców",
        x=190.0,
        y=175.0,
        szybkosc_statystyka=7,
        promien=PROMIEN_BOHATERA,
        kolor=KOLOR_HALTA,
        ksztalt="kolo",
    )
    horace = Bohater(
        imie="Horace",
        rola="Rycerz",
        x=330.0,
        y=175.0,
        szybkosc_statystyka=6,
        promien=PROMIEN_BOHATERA,
        kolor=KOLOR_HORACEGO,
        ksztalt="kwadrat",
    )
    return [will, halt, horace]
