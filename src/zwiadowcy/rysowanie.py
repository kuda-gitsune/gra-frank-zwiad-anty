"""Rysowanie świata gry za pomocą prostych figur geometrycznych w pygame."""

import math

import pygame

from zwiadowcy.postacie import Bohater
from zwiadowcy.swiat import SwiatGry
from zwiadowcy.ustawienia import (
    KOLOR_AKTYWNEGO,
    KOLOR_CELOWNIKA,
    KOLOR_DROGI,
    KOLOR_KRAWEDZI_DROGI,
    KOLOR_LASU,
    KOLOR_LINII_DROGI,
    KOLOR_OBWODKI_BOHATERA,
    KOLOR_TEKSTU,
    KOLOR_TLA_PASKA,
)


def rysuj_droge(ekran: pygame.Surface, swiat: SwiatGry) -> None:
    """Rysuje leśne tło poboczy oraz pas drogi biegnący przez mapę."""
    ekran.fill(KOLOR_LASU)

    prostokat_drogi = pygame.Rect(0, swiat.droga.y, swiat.szerokosc, swiat.droga.wysokosc)
    pygame.draw.rect(ekran, KOLOR_DROGI, prostokat_drogi)

    # Górna i dolna krawędź drogi pomagają szybko ocenić granicę pobocza.
    gorny_y = swiat.droga.y
    dolny_y = swiat.droga.y + swiat.droga.wysokosc
    pygame.draw.line(ekran, KOLOR_KRAWEDZI_DROGI, (0, gorny_y), (swiat.szerokosc, gorny_y), 4)
    pygame.draw.line(ekran, KOLOR_KRAWEDZI_DROGI, (0, dolny_y), (swiat.szerokosc, dolny_y), 4)

    # Przerywana oś pośrodku ułatwia orientację wzdłuż traktu.
    srodek_drogi_y = swiat.droga.y + swiat.droga.wysokosc // 2
    for x in range(20, swiat.szerokosc, 60):
        koniec_x = min(x + 30, swiat.szerokosc)
        pygame.draw.line(
            ekran,
            KOLOR_LINII_DROGI,
            (x, srodek_drogi_y),
            (koniec_x, srodek_drogi_y),
            2,
        )


def rysuj_bohatera(
    ekran: pygame.Surface,
    bohater: Bohater,
    czy_aktywny: bool,
    czcionka_mala: pygame.font.Font,
) -> None:
    """Rysuje pojedynczego bohatera jako figurę geometryczną wraz z kierunkiem patrzenia."""
    srodek_x = int(bohater.x)
    srodek_y = int(bohater.y)
    promien = int(bohater.promien)

    if czy_aktywny:
        pygame.draw.circle(ekran, KOLOR_AKTYWNEGO, (srodek_x, srodek_y), promien + 6, width=3)

    if bohater.ksztalt == "kwadrat":
        prostokat = pygame.Rect(
            srodek_x - promien,
            srodek_y - promien,
            promien * 2,
            promien * 2,
        )
        pygame.draw.rect(ekran, bohater.kolor, prostokat)
        pygame.draw.rect(ekran, KOLOR_OBWODKI_BOHATERA, prostokat, width=2)
    else:
        pygame.draw.circle(ekran, bohater.kolor, (srodek_x, srodek_y), promien)
        pygame.draw.circle(ekran, KOLOR_OBWODKI_BOHATERA, (srodek_x, srodek_y), promien, width=2)

    # Wskaźnik kierunku patrzenia korzysta z funkcji trygonometrycznych cos i sin.
    dlugosc_wskaznika = promien + 14
    koniec_x = int(srodek_x + math.cos(bohater.kat_patrzenia) * dlugosc_wskaznika)
    koniec_y = int(srodek_y + math.sin(bohater.kat_patrzenia) * dlugosc_wskaznika)
    kolor_wskaznika = KOLOR_AKTYWNEGO if czy_aktywny else KOLOR_OBWODKI_BOHATERA
    pygame.draw.line(ekran, kolor_wskaznika, (srodek_x, srodek_y), (koniec_x, koniec_y), 3)

    etykieta = czcionka_mala.render(bohater.imie, True, KOLOR_TEKSTU)
    obszar_etykiety = etykieta.get_rect(center=(srodek_x, srodek_y - promien - 14))
    ekran.blit(etykieta, obszar_etykiety)


def rysuj_celownik(ekran: pygame.Surface, pozycja_myszy: tuple[int, int]) -> None:
    """Rysuje prosty celownik w miejscu kursora myszy."""
    mysz_x, mysz_y = pozycja_myszy
    pygame.draw.circle(ekran, KOLOR_CELOWNIKA, (mysz_x, mysz_y), 9, width=2)
    pygame.draw.line(ekran, KOLOR_CELOWNIKA, (mysz_x - 14, mysz_y), (mysz_x - 5, mysz_y), 2)
    pygame.draw.line(ekran, KOLOR_CELOWNIKA, (mysz_x + 5, mysz_y), (mysz_x + 14, mysz_y), 2)
    pygame.draw.line(ekran, KOLOR_CELOWNIKA, (mysz_x, mysz_y - 14), (mysz_x, mysz_y - 5), 2)
    pygame.draw.line(ekran, KOLOR_CELOWNIKA, (mysz_x, mysz_y + 5), (mysz_x, mysz_y + 14), 2)


def rysuj_pasek_informacji(
    ekran: pygame.Surface,
    swiat: SwiatGry,
    czcionka: pygame.font.Font,
    czcionka_mala: pygame.font.Font,
) -> None:
    """Rysuje górny pasek z nazwą aktywnej postaci i podstawowym sterowaniem."""
    pasek = pygame.Rect(0, 0, swiat.szerokosc, 54)
    pygame.draw.rect(ekran, KOLOR_TLA_PASKA, pasek)

    aktywny = swiat.aktywny_bohater()
    polozenie = "na drodze" if swiat.droga.czy_na_drodze(aktywny.y) else "na poboczu"

    linia_pierwsza = (
        f"Aktywna postać: {aktywny.imie} ({aktywny.rola}) | "
        f"Szybkość: {aktywny.szybkosc_statystyka}/10 | Położenie: {polozenie}"
    )
    linia_druga = "WSAD: ruch | Mysz: celowanie | Shift: zmiana postaci | Esc: wyjście"

    tekst_pierwszy = czcionka.render(linia_pierwsza, True, KOLOR_TEKSTU)
    tekst_drugi = czcionka_mala.render(linia_druga, True, KOLOR_AKTYWNEGO)

    ekran.blit(tekst_pierwszy, (14, 6))
    ekran.blit(tekst_drugi, (14, 31))


def rysuj_gre(
    ekran: pygame.Surface,
    swiat: SwiatGry,
    pozycja_myszy: tuple[int, int],
    czcionka: pygame.font.Font,
    czcionka_mala: pygame.font.Font,
) -> None:
    """Rysuje pełną klatkę gry: drogę, drużynę, celownik i pasek informacji."""
    rysuj_droge(ekran, swiat)

    aktywny = swiat.aktywny_bohater()
    for bohater in swiat.bohaterowie:
        czy_aktywny = bohater is aktywny
        rysuj_bohatera(ekran, bohater, czy_aktywny, czcionka_mala)

    rysuj_celownik(ekran, pozycja_myszy)
    rysuj_pasek_informacji(ekran, swiat, czcionka, czcionka_mala)
