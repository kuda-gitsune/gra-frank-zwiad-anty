"""Testy jednostkowe dla świata gry, przełączania drużyny i rysowania sceny."""

import pygame

from zwiadowcy.rysowanie import rysuj_gre
from zwiadowcy.swiat import utworz_swiat
from zwiadowcy.ustawienia import (
    DROGA_Y,
    KOLOR_DROGI,
    KOLOR_LASU,
    SZEROKOSC_OKNA,
    WYSOKOSC_OKNA,
)


def test_druzyna_ma_trzech_bohaterow_i_startuje_od_willa() -> None:
    """Na starcie mamy trzech bohaterów w kolejności Will, Halt, Horace."""
    swiat = utworz_swiat()
    imiona = [bohater.imie for bohater in swiat.bohaterowie]

    assert imiona == ["Will", "Halt", "Horace"]
    assert swiat.aktywny_bohater().imie == "Will"


def test_przelaczanie_bohaterow_dziala_cyklicznie() -> None:
    """Kolejne wywołania przełączają postacie w pętli: Will -> Halt -> Horace -> Will."""
    swiat = utworz_swiat()

    assert swiat.aktywny_bohater().imie == "Will"
    assert swiat.przelacz_bohatera().imie == "Halt"
    assert swiat.przelacz_bohatera().imie == "Horace"
    assert swiat.przelacz_bohatera().imie == "Will"


def test_aktualizacja_porusza_tylko_aktywnego_bohatera() -> None:
    """Ruch steruje wyłącznie wybranym bohaterem i nie przesuwa towarzyszy."""
    swiat = utworz_swiat()
    will = swiat.bohaterowie[0]
    halt = swiat.bohaterowie[1]
    horace = swiat.bohaterowie[2]

    halt_start = (halt.x, halt.y)
    horace_start = (horace.x, horace.y)
    will_start_x = will.x

    swiat.aktualizuj(1.0, 0.0, 500.0, 300.0, 0.5)

    assert will.x > will_start_x
    assert (halt.x, halt.y) == halt_start
    assert (horace.x, horace.y) == horace_start

    # Po przełączeniu przez Shift porusza się tylko Halt.
    swiat.przelacz_bohatera()
    will_po_ruchu = (will.x, will.y)
    swiat.aktualizuj(0.0, 1.0, 500.0, 500.0, 0.5)

    assert halt.y > halt_start[1]
    assert (will.x, will.y) == will_po_ruchu
    assert (horace.x, horace.y) == horace_start


def test_wykrywanie_czy_pozycja_jest_na_drodze() -> None:
    """Położenie w obrębie pasa traktu zwraca True, a na poboczach False."""
    swiat = utworz_swiat()

    assert swiat.droga.czy_na_drodze(DROGA_Y + 50.0) is True
    assert swiat.droga.czy_na_drodze(DROGA_Y - 30.0) is False
    assert swiat.droga.czy_na_drodze(DROGA_Y + swiat.droga.wysokosc + 30.0) is False


def test_rysowanie_sceny_zmienia_piksele_ekranu() -> None:
    """Rysowanie na powierzchni testowej wypełnia kolorem drogę oraz pobocze lasu."""
    pygame.font.init()
    try:
        ekran = pygame.Surface((SZEROKOSC_OKNA, WYSOKOSC_OKNA))
        swiat = utworz_swiat()
        czcionka = pygame.font.SysFont("arial", 20)
        czcionka_mala = pygame.font.SysFont("arial", 15)

        rysuj_gre(ekran, swiat, (600, 360), czcionka, czcionka_mala)

        piksel_drogi = ekran.get_at((100, DROGA_Y + 20))[:3]
        piksel_lasu = ekran.get_at((900, 600))[:3]

        assert piksel_drogi == KOLOR_DROGI
        assert piksel_lasu == KOLOR_LASU
    finally:
        pygame.font.quit()
