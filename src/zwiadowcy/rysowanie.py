"""Rysowanie drogi, bohaterów, celownika i paska informacji za pomocą figur geometrycznych."""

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
    """Rysuje leśne tło oraz poziomy pas traktu."""
    ekran.fill(KOLOR_LASU)

    prostokat_drogi = pygame.Rect(0, swiat.droga.y, swiat.szerokosc, swiat.droga.wysokosc)
    pygame.draw.rect(ekran, KOLOR_DROGI, prostokat_drogi)

    gorna_krawedz = swiat.droga.y
    dolna_krawedz = swiat.droga.y + swiat.droga.wysokosc
    pygame.draw.line(ekran, KOLOR_KRAWEDZI_DROGI, (0, gorna_krawedz), (swiat.szerokosc, gorna_krawedz), 4)
    pygame.draw.line(ekran, KOLOR_KRAWEDZI_DROGI, (0, dolna_krawedz), (swiat.szerokosc, dolna_krawedz), 4)

    srodek_drogi_y = swiat.droga.y + swiat.droga.wysokosc // 2
    for x in range(20, swiat.szerokosc, 60):
        pygame.draw.line(ekran, KOLOR_LINII_DROGI, (x, srodek_drogi_y), (x + 28, srodek_drogi_y), 3)


def rysuj_bohatera(
    ekran: pygame.Surface,
    bohater: Bohater,
    czy_aktywny: bool,
    czcionka_mala: pygame.font.Font,
) -> None:
    """Rysuje pojedynczego bohatera, kierunek patrzenia i podpis nad głową."""
    srodek_x = int(bohater.x)
    srodek_y = int(bohater.y)
    promien = int(bohater.promien)

    if czy_aktywny:
        pygame.draw.circle(ekran, KOLOR_AKTYWNEGO, (srodek_x, srodek_y), promien + 6, width=3)

    if bohater.ksztalt == "kwadrat":
        prostokat = pygame.Rect(srodek_x - promien, srodek_y - promien, promien * 2, promien * 2)
        pygame.draw.rect(ekran, bohater.kolor, prostokat)
        pygame.draw.rect(ekran, KOLOR_OBWODKI_BOHATERA, prostokat, width=2)
    else:
        pygame.draw.circle(ekran, bohater.kolor, (srodek_x, srodek_y), promien)
        pygame.draw.circle(ekran, KOLOR_OBWODKI_BOHATERA, (srodek_x, srodek_y), promien, width=2)

    dlugosc_wskaznika = promien + 14
    koniec_x = int(srodek_x + math.cos(bohater.kat_patrzenia) * dlugosc_wskaznika)
    koniec_y = int(srodek_y + math.sin(bohater.kat_patrzenia) * dlugosc_wskaznika)
    kolor_wskaznika = KOLOR_AKTYWNEGO if czy_aktywny else KOLOR_OBWODKI_BOHATERA
    pygame.draw.line(ekran, kolor_wskaznika, (srodek_x, srodek_y), (koniec_x, koniec_y), width=3)

    napis_imienia = czcionka_mala.render(bohater.imie, True, KOLOR_TEKSTU)
    obszar_napisu = napis_imienia.get_rect(center=(srodek_x, srodek_y - promien - 14))
    ekran.blit(napis_imienia, obszar_napisu)


def rysuj_celownik(ekran: pygame.Surface, pozycja_myszy: tuple[int, int]) -> None:
    """Rysuje prosty celownik z figur geometrycznych w miejscu kursora myszy."""
    mysz_x, mysz_y = pozycja_myszy
    pygame.draw.circle(ekran, KOLOR_CELOWNIKA, (mysz_x, mysz_y), 9, width=2)
    pygame.draw.line(ekran, KOLOR_CELOWNIKA, (mysz_x - 14, mysz_y), (mysz_x - 5, mysz_y), width=2)
    pygame.draw.line(ekran, KOLOR_CELOWNIKA, (mysz_x + 5, mysz_y), (mysz_x + 14, mysz_y), width=2)
    pygame.draw.line(ekran, KOLOR_CELOWNIKA, (mysz_x, mysz_y - 14), (mysz_x, mysz_y - 5), width=2)
    pygame.draw.line(ekran, KOLOR_CELOWNIKA, (mysz_x, mysz_y + 5), (mysz_x, mysz_y + 14), width=2)


def rysuj_pasek_informacji(
    ekran: pygame.Surface,
    swiat: SwiatGry,
    czcionka: pygame.font.Font,
    czcionka_mala: pygame.font.Font,
) -> None:
    """Rysuje górny pasek ze stanem aktywnej postaci i podstawowym sterowaniem."""
    pasek = pygame.Rect(0, 0, swiat.szerokosc, 54)
    pygame.draw.rect(ekran, KOLOR_TLA_PASKA, pasek)

    bohater = swiat.aktywny_bohater()
    gdzie_stoi = "na drodze" if swiat.droga.czy_na_drodze(bohater.y) else "na poboczu"
    tekst_stanu = (
        f"Aktywna postać: {bohater.imie} ({bohater.rola}) | "
        f"Szybkość: {bohater.szybkosc_statystyka}/10 | Pozycja: {gdzie_stoi}"
    )
    tekst_sterowania = "WSAD: ruch | Mysz: celowanie | Shift: zmiana postaci | Esc: wyjście"

    powierzchnia_stanu = czcionka.render(tekst_stanu, True, KOLOR_TEKSTU)
    powierzchnia_sterowania = czcionka_mala.render(tekst_sterowania, True, KOLOR_AKTYWNEGO)

    ekran.blit(powierzchnia_stanu, (16, 6))
    ekran.blit(powierzchnia_sterowania, (16, 30))


def rysuj_gre(
    ekran: pygame.Surface,
    swiat: SwiatGry,
    pozycja_myszy: tuple[int, int],
    czcionka: pygame.font.Font,
    czcionka_mala: pygame.font.Font,
) -> None:
    """Rysuje całą scenę gry w czytelnej kolejności warstw."""
    rysuj_droge(ekran, swiat)

    for indeks, bohater in enumerate(swiat.bohaterowie):
        czy_aktywny = indeks == swiat.indeks_aktywnego
        rysuj_bohatera(ekran, bohater, czy_aktywny, czcionka_mala)

    rysuj_celownik(ekran, pozycja_myszy)
    rysuj_pasek_informacji(ekran, swiat, czcionka, czcionka_mala)
