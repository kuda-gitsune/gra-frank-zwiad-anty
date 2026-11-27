"""Stan świata gry, drogi oraz przełączanie aktywnego bohatera."""

from dataclasses import dataclass

from zwiadowcy.postacie import Bohater, utworz_druzyne
from zwiadowcy.ustawienia import DROGA_WYSOKOSC, DROGA_Y, SZEROKOSC_OKNA, WYSOKOSC_OKNA


@dataclass
class Droga:
    """Poziomy pas traktu przebiegający przez mapę."""

    y: int
    wysokosc: int

    def czy_na_drodze(self, pozycja_y: float) -> bool:
        """Sprawdza, czy podana współrzędna Y znajduje się na trakcie."""
        return self.y <= pozycja_y <= self.y + self.wysokosc


@dataclass
class SwiatGry:
    """Przechowuje stan mapy oraz steruje aktualnie wybranym bohaterem."""

    szerokosc: int
    wysokosc: int
    droga: Droga
    bohaterowie: list[Bohater]
    indeks_aktywnego: int = 0

    def aktywny_bohater(self) -> Bohater:
        """Zwraca bohatera, którym w tej chwili steruje gracz."""
        return self.bohaterowie[self.indeks_aktywnego]

    def przelacz_bohatera(self) -> Bohater:
        """Przełącza sterowanie cyklicznie na kolejną postać (klawisz Shift)."""
        self.indeks_aktywnego = (self.indeks_aktywnego + 1) % len(self.bohaterowie)
        return self.aktywny_bohater()

    def aktualizuj(
        self,
        kierunek_x: float,
        kierunek_y: float,
        mysz_x: float,
        mysz_y: float,
        czas_klatki: float,
    ) -> None:
        """Aktualizuje ruch i celowanie tylko dla aktywnego bohatera."""
        bohater = self.aktywny_bohater()
        bohater.porusz(kierunek_x, kierunek_y, czas_klatki, self.szerokosc, self.wysokosc)
        bohater.ustaw_kierunek_patrzenia(mysz_x, mysz_y)


def utworz_swiat() -> SwiatGry:
    """Tworzy domyślny świat Etapu 1 z drogą i trzema bohaterami."""
    droga = Droga(y=DROGA_Y, wysokosc=DROGA_WYSOKOSC)
    druzyna = utworz_druzyne()
    return SwiatGry(
        szerokosc=SZEROKOSC_OKNA,
        wysokosc=WYSOKOSC_OKNA,
        droga=droga,
        bohaterowie=druzyna,
    )
